# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Search an idea bank without external models: multi-view BM25 + char-4gram TF-IDF cosine,
fused with Reciprocal Rank Fusion and optional Personalized PageRank (--graph).

Usage:
  uv run idea_search.py <bank-root> index                     # write lightweight JSON index summary
  uv run idea_search.py <bank-root> search "<text>" [-k 30] [--type brick|card|lens|move] [--graph] [--prompt] [--json]
  uv run idea_search.py <bank-root> like <brick-slug> [-k 10] [--other-fields] [--json]

Chunks: a brick gives a signature view, a gloss view (title, description, prose), one view per
field in `names`, one per migration paragraph and one for `# Where it fails`. A card gives its
head, one chunk per layer section, and one per Recipe, Raw and Mutations row. Lenses and moves
are one chunk each. Generated `# Related` sections are excluded: `--graph` uses the links directly.

Pass `--prompt` on `search` to print a shuffled candidate packet (gloss, signature, fails_when) so
the calling agent judges and categorizes structure in-context without calling external LLM APIs.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
_spec = importlib.util.spec_from_file_location("idea_index", HERE / "idea_index.py")
ix = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ix)

CACHE = Path(".index") / "search.json"
TYPES = {"brick": "Brick", "card": "Idea Card", "lens": "Lens", "move": "Move"}
REL_RE = ix.REL_RE


# ---------- chunks ----------

def sections(body: str) -> list[tuple[str, str]]:
    """Top-level `# Heading` sections of a body, generated Related block removed."""
    body = REL_RE.sub("\n", body)
    out, head, buf = [], "", []
    for line in body.splitlines():
        if line.startswith("# "):
            if head or "".join(buf).strip():
                out.append((head, "\n".join(buf).strip()))
            head, buf = line[2:].strip(), []
        else:
            buf.append(line)
    if head or "".join(buf).strip():
        out.append((head, "\n".join(buf).strip()))
    return out


def paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def table_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and not set(s) <= set("|-: "):
            rows.append([c.strip() for c in s.strip("|").split("|")])
    return rows[1:] if rows else []  # drop the header row


def items(text: str) -> list[str]:
    """List items, quote lines and table rows of a section, one per entry."""
    out = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith(("- ", "* ", "> ")) or re.match(r"^\d+\.\s", s):
            out.append(s.lstrip("-*> ").strip())
        elif out and s and not s.startswith("|") and not s.startswith("#"):
            out[-1] += " " + s
    return out or ([r for r in (" | ".join(row) for row in table_rows(text))] if "|" in text else paragraphs(text))


def chunks(concepts: list[dict]) -> list[dict]:
    """Every searchable chunk: {slug, type, view, title, text, mentions, field}."""
    card_slugs = {c["slug"] for c in concepts if c["fm"]["type"] == "Idea Card"}
    out = []

    def add(c, view, text, field=None):
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            mentions = sorted({s for s in card_slugs if s in text})
            out.append({
                "slug": c["slug"],
                "type": c["fm"]["type"],
                "view": view,
                "title": c["fm"].get("title") or c["slug"],
                "text": text,
                "mentions": mentions,
                "field": field,
            })

    for c in concepts:
        fm, t = c["fm"], c["fm"]["type"]
        secs = sections(c["body"])
        head = f"{fm.get('title', '')}. {fm.get('description', '')}"
        if t == "Brick":
            sig = dict(secs).get("Signature", "")
            sig_list = "\n".join(l for l in sig.splitlines() if l.strip().startswith("- **"))
            prose = "\n".join(l for l in sig.splitlines() if not l.strip().startswith("- **"))
            add(c, "sig", re.sub(r"\*\*", "", sig_list) or fm.get("description", ""))
            add(c, "gloss", f"{head} {prose}")
            names = fm.get("names") if isinstance(fm.get("names"), dict) else {}
            for field, ns in names.items():
                add(c, "names", f"{field}: " + "; ".join(map(str, ix.as_list(ns))), field=field)
            for p in paragraphs(dict(secs).get("Migrations", "")):
                add(c, "mig", p)
            add(c, "fails", dict(secs).get("Where it fails", "") or str(fm.get("fails_when") or ""))
        elif t == "Idea Card":
            add(c, "head", head, field=fm.get("field"))
            for h, text in secs:
                if h.startswith("Recipe"):
                    for row in table_rows(text):
                        add(c, "recipe", " | ".join(row), field=fm.get("field"))
                elif h in ("Raw", "Mutations", "Gems"):
                    for it in items(text):
                        add(c, h.lower(), it, field=fm.get("field"))
                elif text:
                    add(c, "layer", f"{h}: {text}", field=fm.get("field"))
        elif t in ("Lens", "Move"):
            add(c, "whole", head + " " + " ".join(f"{h}: {x}" for h, x in secs))
    return out


# ---------- lexical + subword TF-IDF + graph ----------

TOKEN = re.compile(r"[a-z0-9]+")


def toks(s: str) -> list[str]:
    return [t for t in TOKEN.findall(s.lower()) if t not in ix.STOP and len(t) > 1]


def subword_terms(s: str) -> list[str]:
    """Word tokens plus character 4-grams so morphological variants match offline."""
    words = toks(s)
    terms: list[str] = []
    for w in words:
        terms.append(f"w:{w}")
        if len(w) >= 4:
            padded = f"^{w}$"
            for i in range(len(padded) - 3):
                terms.append(f"c:{padded[i:i + 4]}")
        elif len(w) >= 3:
            terms.append(f"c:{w}")
    return terms


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.2, b: float = 0.75):
        self.tf = [Counter(toks(d)) for d in docs]
        self.len = [sum(t.values()) for t in self.tf]
        self.avg = (sum(self.len) / len(self.len)) if self.len else 1.0
        df = Counter(w for t in self.tf for w in t)
        n = len(docs)
        self.idf = {w: math.log(1 + (n - d + 0.5) / (d + 0.5)) for w, d in df.items()}
        self.k1, self.b = k1, b

    def scores(self, q: str) -> list[float]:
        s = [0.0] * len(self.tf)
        avg = self.avg or 1.0
        for w in set(toks(q)):
            idf = self.idf.get(w)
            if idf is None:
                continue
            for i, t in enumerate(self.tf):
                f = t.get(w)
                if f:
                    s[i] += idf * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / avg))
        return s


class TfidfCosine:
    """L2-normalized sparse TF-IDF over words + character 4-grams with inverted posting lists."""

    def __init__(self, docs: list[str], term_fn=subword_terms):
        self.term_fn = term_fn
        self.n = len(docs)
        tfs = [Counter(term_fn(d)) for d in docs]
        df = Counter(term for c in tfs for term in c)
        self.idf = {term: math.log((self.n + 1) / (d + 1)) + 1.0 for term, d in df.items()}
        self.vecs: list[dict[str, float]] = []
        self.postings: dict[str, list[tuple[int, float]]] = defaultdict(list)
        for i, c in enumerate(tfs):
            raw = {
                term: (1.0 + math.log(cnt)) * self.idf[term] * (1.4 if term.startswith("w:") else 0.7)
                for term, cnt in c.items()
            }
            norm = math.sqrt(sum(v * v for v in raw.values()))
            if norm > 0:
                vec = {term: val / norm for term, val in raw.items()}
                for term, w in vec.items():
                    self.postings[term].append((i, w))
            else:
                vec = {}
            self.vecs.append(vec)

    def _query_vec(self, q: str) -> dict[str, float]:
        c = Counter(self.term_fn(q))
        raw = {
            term: (1.0 + math.log(cnt)) * self.idf[term] * (1.4 if term.startswith("w:") else 0.7)
            for term, cnt in c.items()
            if term in self.idf
        }
        norm = math.sqrt(sum(v * v for v in raw.values()))
        return {term: val / norm for term, val in raw.items()} if norm > 0 else {}

    def scores(self, q: str) -> list[float]:
        qv = self._query_vec(q)
        out = [0.0] * self.n
        for term, qw in qv.items():
            for i, dw in self.postings.get(term, ()):
                out[i] += qw * dw
        return out

    def cosine(self, i: int, j: int) -> float:
        a, b = self.vecs[i], self.vecs[j]
        if len(a) > len(b):
            a, b = b, a
        return sum(val * b[k] for k, val in a.items() if k in b)


def graph(concepts: list[dict]) -> dict[str, set[str]]:
    """Undirected links between concepts, keyed `type:slug`; roles become `role:<tag>` nodes."""
    g: dict[str, set[str]] = defaultdict(set)
    node = {c["slug"]: f"{c['fm']['type']}:{c['slug']}" for c in concepts}

    def link(a, b):
        if a and b and a != b:
            g[a].add(b)
            g[b].add(a)

    for c in concepts:
        fm, me = c["fm"], node[c["slug"]]
        t = fm["type"]
        if t == "Brick":
            for k in ix.as_list(fm.get("cards")):
                link(me, node.get(k))
            for r in ix.brick_roles(fm):
                link(me, f"role:{r}")
        elif t == "Idea Card":
            for key_ in ("bricks", "lenses", "moves"):
                for k in ix.as_list(fm.get(key_)):
                    link(me, node.get(k))
            if fm.get("parent"):
                link(me, node.get(fm["parent"]))
        elif t == "Lens":
            for k in ix.as_list(fm.get("cards")):
                link(me, node.get(k))
        elif t == "Move":
            for key_ in ("parent", "child", "card", "from_brick", "to_brick", "brick"):
                link(me, node.get(fm.get(key_) or ""))
    return g


def ppr(g: dict[str, set[str]], seeds: dict[str, float], alpha: float = 0.5, iters: int = 30,
        drop: set[str] = frozenset()) -> dict[str, float]:
    """Personalized PageRank by power iteration; `drop` nodes are removed from the graph."""
    tot = sum(seeds.values()) or 1.0
    p = {n: w / tot for n, w in seeds.items() if n not in drop}
    r = dict(p)
    for _ in range(iters):
        nxt = defaultdict(float)
        for n, w in r.items():
            nb = [m for m in g.get(n, ()) if m not in drop]
            if nb:
                share = (1 - alpha) * w / len(nb)
                for m in nb:
                    nxt[m] += share
        for n, w in p.items():
            nxt[n] += alpha * w
        r = nxt
    return dict(r)


def rrf(*ranked: list[str], k: int = 60) -> dict[str, float]:
    s: dict[str, float] = defaultdict(float)
    for lst in ranked:
        for i, n in enumerate(lst):
            s[n] += 1.0 / (k + i + 1)
    return s


# ---------- the index ----------

class Index:
    def __init__(self, root: Path, write_cache: bool = False):
        self.root = root
        self.concepts = ix.load(root)
        self.by_node = {f"{c['fm']['type']}:{c['slug']}": c for c in self.concepts}
        self.chunks = chunks(self.concepts)
        chunk_texts = [f"{c['title']} {c['text']}" for c in self.chunks]
        self.bm25 = BM25(chunk_texts)
        self.tfidf = TfidfCosine(chunk_texts)
        self.sig_rows = [i for i, c in enumerate(self.chunks) if c["view"] == "sig"]
        self.gloss_rows = {self.chunks[i]["slug"]: j for j, i in enumerate(i for i, c in enumerate(self.chunks) if c["view"] == "gloss")}
        self.sig_tfidf = TfidfCosine([self.chunks[i]["text"] for i in self.sig_rows])
        self.gloss_tfidf = TfidfCosine([c["text"] for c in self.chunks if c["view"] == "gloss"])
        self.g = graph(self.concepts)
        self.node = [f"{c['type']}:{c['slug']}" for c in self.chunks]
        if write_cache:
            self.write_summary()

    def write_summary(self) -> Path:
        counts = Counter(c["fm"]["type"] for c in self.concepts)
        fields = sorted({f for c in self.concepts if c["fm"]["type"] == "Brick" for f in ix.brick_fields(c["fm"])})
        roles = sorted({r for c in self.concepts if c["fm"]["type"] == "Brick" for r in ix.brick_roles(c["fm"])})
        payload = {
            "concepts": len(self.concepts),
            "chunks": len(self.chunks),
            "by_type": dict(sorted(counts.items())),
            "fields": fields,
            "roles_count": len(roles),
            "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        out = self.root / CACHE
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_name(out.stem + ".tmp.json")
        tmp.write_text(json.dumps(payload, indent=2) + "\n")
        tmp.replace(out)
        return out

    def _best(self, scores: list[float], mask: list[bool]) -> list[tuple[str, float, int]]:
        best: dict[str, tuple[float, int]] = {}
        for i, allowed in enumerate(mask):
            if not allowed or scores[i] <= 0.0:
                continue
            n = self.node[i]
            if n not in best or scores[i] > best[n][0]:
                best[n] = (float(scores[i]), i)
        return sorted(((n, s, i) for n, (s, i) in best.items()), key=lambda x: -x[1])

    def mask(self, types: set[str] | None = None, views: set[str] | None = None, keep=None) -> list[bool]:
        return [
            (types is None or c["type"] in types)
            and (views is None or c["view"] in views)
            and (keep is None or keep(c))
            for c in self.chunks
        ]

    def search(self, qtext: str, mask: list[bool], *, lexical: bool = True, tfidf: bool = True,
               use_graph: bool = False, wide: int = 30, drop_nodes: set[str] = frozenset()) -> list[dict]:
        lists, best_chunk, tfidf_rank, lex_rank = [], {}, [], []
        if tfidf:
            t_hits = self._best(self.tfidf.scores(qtext), mask)[:wide]
            tfidf_rank = [n for n, _, _ in t_hits]
            lists.append(tfidf_rank)
            for n, _, i in t_hits:
                best_chunk.setdefault(n, i)
        if lexical:
            l_hits = self._best(self.bm25.scores(qtext), mask)[:wide]
            lex_rank = [n for n, _, _ in l_hits]
            lists.append(lex_rank)
            for n, _, i in l_hits:
                best_chunk.setdefault(n, i)
        fused = rrf(*lists)
        allowed = {self.node[i] for i, ok in enumerate(mask) if ok}
        if use_graph and fused:
            seeds = dict(sorted(fused.items(), key=lambda kv: -kv[1])[:10])
            pr = ppr(self.g, seeds, drop=set(drop_nodes))
            graph_rank = [n for n, _ in sorted(pr.items(), key=lambda kv: -kv[1]) if n in allowed][:wide]
            fused = rrf(*lists, graph_rank)
        ranked = sorted(((n, s) for n, s in fused.items() if n in allowed), key=lambda kv: -kv[1])
        out = []
        for n, s in ranked:
            c = self.by_node[n]
            i = best_chunk.get(n)
            out.append({
                "node": n,
                "slug": c["slug"],
                "type": c["fm"]["type"],
                "title": c["fm"].get("title"),
                "score": round(s, 5),
                "tfidf_rank": tfidf_rank.index(n) + 1 if n in tfidf_rank else None,
                "lexical_rank": lex_rank.index(n) + 1 if n in lex_rank else None,
                "via": (self.chunks[i]["view"] + ": " + self.chunks[i]["text"][:160]) if i is not None else "graph",
            })
        return out

    def like(self, slug: str, k: int, other_fields: bool) -> list[dict]:
        """Bricks with a similar structural signature, with topic overlap shown beside it."""
        rows = {self.chunks[i]["slug"]: j for j, i in enumerate(self.sig_rows)}
        if slug not in rows:
            raise SystemExit(f"idea_search: no brick named {slug}")
        fm = self.by_node[f"Brick:{slug}"]["fm"]
        my_fields = ix.brick_fields(fm)
        my_sig_idx = rows[slug]
        my_gloss_idx = self.gloss_rows.get(slug)
        out = []
        for s2, j in rows.items():
            if s2 == slug:
                continue
            fm2 = self.by_node[f"Brick:{s2}"]["fm"]
            if fm2.get("status") == "deprecated":
                continue
            shared = sorted(my_fields & ix.brick_fields(fm2))
            if other_fields and shared:
                continue
            sig_sim = self.sig_tfidf.cosine(my_sig_idx, j)
            g2 = self.gloss_rows.get(s2)
            topic = self.gloss_tfidf.cosine(my_gloss_idx, g2) if (my_gloss_idx is not None and g2 is not None) else 0.0
            out.append({
                "slug": s2,
                "title": fm2.get("title"),
                "signature_sim": round(sig_sim, 4),
                "topic_sim": round(topic, 4),
                "shared_fields": shared,
                "shared_roles": sorted(ix.brick_roles(fm) & ix.brick_roles(fm2)),
            })
        out.sort(key=lambda r: (-r["signature_sim"], -r["topic_sim"], r["slug"]))
        return out[:k]


# ---------- agent-in-context structure judging packet ----------

RERANK_PROMPT = """You match a passage or concept to existing idea bricks in a bank.
A brick is a structure named by the job it does: input, output, objective, constraint, fails_when.
Fields rename the same structure, so ignore domain words and compare relations: does the query's
input map to the brick's input, its goal to the objective, and its limit to the constraint?

Query:
{query}

Candidate bricks (shuffled to avoid position bias):
{cands}

Rank the candidates whose structure matches best first (at most 10), or categorize into structural families.
JSON format if applying with `apply_rerank`: {{"ranked": ["slug", ...]}}
"""


def rerank_prompt(idx: "Index", query: str, slugs: list[str]) -> str:
    sig = {c["slug"]: c["text"] for c in idx.chunks if c["view"] == "sig"}
    gloss = {c["slug"]: c["text"] for c in idx.chunks if c["view"] == "gloss"}
    fails = {c["slug"]: c["text"] for c in idx.chunks if c["view"] == "fails"}
    cands = list(slugs)
    random.Random(query).shuffle(cands)
    lines = []
    for j, a in enumerate(cands):
        f_txt = f"\n   fails_when: {fails[a][:200]}" if fails.get(a) else ""
        lines.append(f"{j + 1}. `{a}`: {gloss.get(a, '')[:300]}\n   {sig.get(a, '')[:400]}{f_txt}")
    return RERANK_PROMPT.format(query=query, cands="\n".join(lines))


def apply_rerank(reply: str, slugs: list[str]) -> list[str]:
    """Ranked slugs first (only those in the shortlist), then the rest in fused order."""
    m = re.search(r"\{.*\}", reply, re.S)
    ranked = json.loads(m.group(0)).get("ranked", []) if m else None
    if not isinstance(ranked, list):
        raise ValueError("no ranked list in the rerank reply")
    head = [a for a in dict.fromkeys(ranked) if a in slugs]
    return head + [a for a in slugs if a not in head]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", type=Path)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("index", help="write lightweight JSON summary cache")
    s = sub.add_parser("search", help="offline search: BM25 + char-4gram TF-IDF + optional graph")
    s.add_argument("query")
    s.add_argument("-k", type=int, default=30)
    s.add_argument("--type", choices=sorted(TYPES), action="append")
    s.add_argument("--graph", action="store_true", help="add Personalized PageRank over the links")
    s.add_argument("--prompt", action="store_true",
                   help="print a shuffled candidate packet for the active agent to judge/categorize in-context")
    s.add_argument("--json", action="store_true")
    lk = sub.add_parser("like", help="bricks whose signature is close to this brick's")
    lk.add_argument("slug")
    lk.add_argument("-k", type=int, default=10)
    lk.add_argument("--other-fields", action="store_true", help="only bricks that share no field with it")
    lk.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not a.root.is_dir():
        print(f"idea_search: {a.root} is not a directory", file=sys.stderr)
        return 2
    idx = Index(a.root, write_cache=(a.cmd == "index"))
    if a.cmd == "index":
        print(f"idea_search: {len(idx.concepts)} concepts, {len(idx.chunks)} chunks, cache {a.root / CACHE}")
        return 0
    if a.cmd == "search":
        types = {TYPES[t] for t in a.type} if a.type else None
        res = idx.search(a.query, idx.mask(types=types), use_graph=a.graph)[:a.k]
        if a.prompt:
            brick_slugs = [r["slug"] for r in res if r["type"] == "Brick"]
            if a.json:
                print(json.dumps({"results": res, "prompt": rerank_prompt(idx, a.query, brick_slugs)}, indent=1))
            else:
                print(rerank_prompt(idx, a.query, brick_slugs))
            return 0
        if a.json:
            print(json.dumps(res, indent=1))
        else:
            for r in res:
                print(f"{r['type']:9} {r['slug']}  (tfidf {r['tfidf_rank'] or '-'}, lexical {r['lexical_rank'] or '-'})\n"
                      f"          {r['title']}\n          via {r['via']}")
        return 0
    res = idx.like(a.slug, a.k, a.other_fields)
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        for r in res:
            print(f"{r['signature_sim']:.3f} sig  {r['topic_sim']:.3f} topic  {r['slug']}  fields shared: "
                  f"{', '.join(r['shared_fields']) or '(none)'}  roles: {', '.join(r['shared_roles']) or '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
