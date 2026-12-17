---
name: concept-atlas
description: "Explore and learn any concept, term, problem, or mechanism across all disciplines (sciences, medicine, economics, finance, law, philosophy, history, design, strategy, engineering, arts, computing — never limited to IT). Maps taxonomy (tree), functional ontology (directed labeled graph), multi-lens Lego/brick cuts (`brick-cut`), nearby problems/solutions, and distant cross-field structural twins (with analogy breaks and 2-field combination sparks for `idea-forge` and `idea-mine`). Produces verified, source-ranked 'where to learn' links (Wikipedia strictly last) and a 5-view interactive HTML + SVG/Canvas visual atlas (Macro Graph, in-place Cluster Subgraphs, Lego/Brick Cuts, Taxonomy Tree, Bridges & 2-Field Combiner, Node Drawer, Download SVG, Copy Mermaid) without external engines. Not for rewriting a brief or code into one lens (`reframe`, `reframe-as`), explaining repo code (`teach`), filing cards into `$IDEA_HOME` (`idea-mine`), or running recombination kill-tests (`idea-forge`)."
---

# Concept Atlas

Build a cross-disciplinary map for learning a concept deeply: its exact terms, hierarchy, functional relationships, multi-lens Lego bricks, distant structural twins across unrelated fields, verified learning sources (Wikipedia strictly last), and a 5-view interactive visual atlas.

Match the user's chat language in explanations while keeping canonical technical terms exact in English and the source field's vocabulary.

## Modes

- **Full Atlas (default):** Deliver the written map plus a self-contained 5-view HTML + SVG/Canvas visual atlas at `atlas/YYMMDD-<slug>/index.html` in the active project (never directly in `~`; use `~/workspace/research/YYMMDD-<slug>/index.html` when invoked from `~`).
- **Brief:** When the user asks for a quick explanation or text-only map, deliver Steps 1–3 and 6 cleanly without generating an HTML file.
- **Drill-down:** Zoom into one node, problem cluster, lens cut, or 2-field bridge from an existing atlas or topic, adding finer sub-bricks, primary citations, and a focused subgraph or spark seeds.

## Step 1: Disambiguate and Extract the Structural Signature

If the prompt or term spans multiple distinct senses across fields, list the 2–3 plausible senses first, each with its canonical field term and one concrete sign that separates it from the others. Pick the intended sense (or map both if comparing fields) and state why.

State the **job-level structural signature** stripped of home-field jargon so distant fields match cleanly:
- **Role (verb phrase):** what job it performs (`allocates scarce capacity`, `detects drift before failure`, `stabilizes feedback`).
- **Input -> Output:** what enters and what leaves.
- **Objective & Constraint:** what it optimizes under what limit.

## Step 2: Map the Four Rings + Fractal Lego Cuts

1. **Ring 1 — Taxonomy & Core Terms (8–14 terms):**
   Rank by explanatory leverage. For each term give a 1-sentence plain definition, taxonomy slot (`parent -> term -> subtypes / siblings / opposite`), and the problem it names, causes, or solves.
2. **Ring 2 — Functional Ontology (directed labeled graph):**
   Connect terms with concrete verb-phrase edges (`solves`, `causes`, `prevents`, `composes with`, `trades off against`, `contrasts with`, `special case of`, `avoids`). Include 1–3 **isolated or loosely coupled peers** where knowing why they do *not* solve the same problem sharpens the boundary.
3. **Ring 2b — Multi-Lens Fractal Lego / Brick Cuts:**
   Apply `../brick-cut/SKILL.md` when installed (otherwise cut directly using 2–3 lenses such as `mechanism`, `cost-or-energy`, and `control-boundary`): slice the central concept and 2–4 key nodes into Level-1 job-named bricks (`Input`, `Output`, `Objective`, `Constraint`, `fails_when`), then drill any bundled Level-1 brick one level deeper into 2–4 Level-2 atomic sub-bricks (stopping only when a piece loses an independent `fails_when` or cross-field twin). Keep each `cut: <lens>` distinct. For each sharp sub-brick, note 1 distant field that reuses that piece and 1 single-brick mutation (`remove`, `invert`, `swap`, `add-gate`).
4. **Ring 3 — Cross-Field Structural Twins (3–5 distant disciplines):**
   Go beyond adjacent fields into genuinely distant domains (for example: physics, evolutionary biology, medicine, macroeconomics, contract law, military logistics, architecture, ecology, music theory, ethics, manufacturing). For each twin give: **Term & Field**, **Shared structural signature**, **How that field uses or solves it**, **Where the analogy breaks**, and a **Spark question** ("what if we borrow X from Field B into Field A?").
5. **Ring 4 — Near-Miss Problems & Competing Solutions:**
   Pair look-alike concepts or solutions and state the single diagnostic test that tells them apart, plus 2–3 blind spots learners routinely miss.

### Optional Read-Only `$IDEA_HOME` Bank Check

If `$IDEA_HOME`, `~/ideas`, or `~/.config/idea.config.toml` exists and `../idea-bank/SKILL.md` is installed (non-blocking — if `ideabank` and `uv` are both missing, fall back to `rg -i -l "<term1>|<term2>" $IDEA_HOME/bricks`, built-in Grep, and `$IDEA_HOME/bricks/index.md`):
- If `ideabank` is missing from `PATH` (`command -v ideabank`), note once that they can optionally install it (`mise use -g 'cargo:samhvw8/ideabank@branch:main'` or `cargo install --git https://github.com/samhvw8/ideabank`), then continue with `idea_search.py` or `rg` (ripgrep) + `bricks/index.md`.
- If `ideabank` is present and `idea.config.toml` is missing (`ideabank config`), mention once they can run `ideabank config init --yes` (BM25-only `--no-embeddings` or a model + `ideabank download`) while continuing with `ideabank search --mode bm25`.
- Inspect `$IDEA_HOME/bricks/index.md` directly or run `ideabank search "<signature>" --type brick -k 15` (or `idea_search.py <bank> search "<signature>" --type brick --prompt`) using the structural signature:
- Badge matching nodes and Level-1/Level-2 sub-bricks using 3 explicit tiers:
  - `In Bank (Exact: <slug>)` — 1:1 structural match already exists in `$IDEA_HOME`.
  - `Sub-Brick Split (of <slug>)` — finer atomic cut inside a broader existing bank brick.
  - `New / Unbanked` — genuinely absent from `$IDEA_HOME` (or an unbanked migration-gap twin).
- Whenever `$IDEA_HOME` is checked, surface a **Bank Addition Candidates (Review Before Filing)** panel/table listing every `New / Unbanked` and `Sub-Brick Split` candidate with:
  - **Suggested Action:** `Add New` / `Split Existing` / `Skip (Covered or Plumbing)`
  - **Confidence (`High` / `Medium` / `Low`):** graded from search overlap, distinctness of `fails_when`, and transfer breadth
  - **Evidence / Proof:** nearest `$IDEA_HOME` match + search score, distinct `fails_when`, and >=2 unrelated field twins
  - **Why It Might Be Wrong:** explicit skeptical caveat (overlap risk, too narrow, or implementation plumbing) so the user can approve or reject before filing
- Never write, edit, or commit files in `$IDEA_HOME` automatically unless the user explicitly approves candidates to mine or forge.

## Step 3: Verified "Where to Learn" Ladder (Wikipedia Strictly Last)

Follow [references/source-ladder.md](references/source-ladder.md).

- Rank resources **Tier 1 (Primary / Canonical)** -> **Tier 2 (Curated Learning: university courses, field encyclopedias, textbooks, visual explainers)** -> **Tier 3 (Last resort / bottom only: Wikipedia)**.
- Never place Wikipedia first or use it as the sole definition when Tier 1 or Tier 2 exists. Label any bottom Wikipedia entry `Quick overview (Wikipedia)`.
- Provide a **3-Step Learning Path**: *10-minute intuition* -> *Deep mastery (course/textbook)* -> *Primary source*.
- Open and verify every URL live using your web-search/fetch tools to confirm HTTP 200 and accurate usage. Drop unconfirmed links; never guess URLs offline.

## Step 4: 5-View Interactive Visual Atlas (HTML + SVG/Canvas)

Follow [references/atlas-views.md](references/atlas-views.md).

Generate one self-contained offline HTML file (`<!doctype html>`, zero external CDN or third-party diagram-engine dependency) supporting tabs, keyboard shortcuts (`1–5`, `/`, `Esc`), and in-place drill-down across five views:
1. **Macro Graph (SVG):** GoF-style labeled ontology graph across fields plus isolated boundary peers.
2. **Cluster Subgraphs (in-place drill-down + sub-tabs):** Focused 5–10 node subgraphs with `Macro > Cluster` breadcrumb navigation.
3. **Lego / Brick Cuts (interactive lens switcher + SVG explosion):** Pick a concept and switch lenses (`Mechanism`, `Cost / Energy`, `Control Boundary`, etc.) to inspect its job-named sub-bricks, distant-field reuse, and single-brick mutations.
4. **Taxonomy Tree / Mindmap (SVG):** Collapsible parent-child hierarchy with field badges and problem tags.
5. **Bridges & 2-Field Combiner (HTML):** Filterable cross-field bridge cards plus an interactive **2-Field Combiner & Question Builder** (`Sub-Brick` + `Operator` + `Target Field` -> live spark question, likely break point, and one-click copyable `idea-forge` prompt).

Wire a **Node Inspector Drawer** across every view plus **Download SVG** and **Copy Mermaid** buttons, keeping the top-right corner clear of fixed controls. Verify the rendered HTML visually in a browser or headless screenshot whenever browser tools are available. When a standalone static SVG, PNG, Excalidraw, or Drafft.ink export is preferred over the 5-view HTML atlas, render a `patternmap` diagram via `eleganchart` (`--preset pattern` or `--preset pattern-ink`).

## Step 5: Idea-Work Handoff (`idea-forge` and `idea-mine`)

Close with:
- **2–4 `idea-forge` seeds:** role-level recombination hypotheses (`swap/combine [Sub-Brick from Field B] into [Role in Field A]`, structural signature, expected gain, `fails_when` kill check).
- **2–3 `idea-mine` targets:** Tier 1 primary papers, books, or systems from Step 3 best suited for breaking into Idea Cards later.
