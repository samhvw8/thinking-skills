"""Tests for idea_search.py (pure stdlib BM25 + char-4gram TF-IDF, zero numpy/models).
Run: uv run --with pytest --with pyyaml pytest <this dir>"""
import importlib.util
import json
import shutil
from pathlib import Path

import pytest

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("idea_search", HERE / "idea_search.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
BANK = HERE / "fixtures" / "bank"


@pytest.fixture
def bank(tmp_path):
    dst = tmp_path / "bank"
    shutil.copytree(BANK, dst)
    S.ix.main([str(dst), "--write"])  # body signatures and Related blocks, as in a real bank
    return dst


def test_chunks_skip_related_and_split_views(bank):
    ch = S.chunks(S.ix.load(bank))
    assert not any("related:begin" in c["text"] or "Used in [" in c["text"] for c in ch)
    views = {(c["slug"], c["view"]) for c in ch}
    assert ("sparse-overcomplete-code", "sig") in views
    names = [c for c in ch if c["slug"] == "sparse-overcomplete-code" and c["view"] == "names"]
    assert {c["field"] for c in names} == {"neuroscience", "machine-learning", "interpretability"}
    sig = next(c for c in ch if c["slug"] == "sparse-overcomplete-code" and c["view"] == "sig")
    assert sig["text"].startswith("- Input: signal")


def test_index_writes_json_summary(bank):
    idx = S.Index(bank, write_cache=False)
    assert not (bank / S.CACHE).exists()
    out = idx.write_summary()
    assert out.is_file()
    data = json.loads(out.read_text())
    assert data["concepts"] == len(idx.concepts)
    assert data["chunks"] == len(idx.chunks)


def test_search_finds_brick_by_words_and_morphology(bank):
    idx = S.Index(bank)
    q = "learning dictionaries so signals mix sparsely"
    res = idx.search(q, idx.mask(types={"Brick"}))
    assert res[0]["slug"] == "sparse-overcomplete-code"
    assert all(r["type"] == "Brick" for r in res)


def test_mask_removes_chunks(bank):
    idx = S.Index(bank)
    m = idx.mask(types={"Brick"}, keep=lambda c: c["slug"] != "sparse-overcomplete-code")
    q = "sparse coefficients"
    res = idx.search(q, m)
    assert "sparse-overcomplete-code" not in {r["slug"] for r in res}


def test_bm25_prefers_rare_shared_word():
    b = S.BM25(["the cat sat", "the dog sat", "a dictionary of bricks"])
    s = b.scores("dictionary sat")
    assert s.index(max(s)) == 2


def test_tfidf_cosine_matches_subword_variants():
    tf = S.TfidfCosine(["hysteretic memory loop", "orthogonal linear transform"])
    s = tf.scores("hysteresis looping")
    assert s[0] > s[1] and s[0] > 0


def test_ppr_spreads_and_respects_drop():
    g = {"a": {"b"}, "b": {"a", "c"}, "c": {"b"}}
    r = S.ppr(g, {"a": 1.0})
    assert r["a"] > r["b"] > r["c"] > 0
    assert "c" not in S.ppr(g, {"a": 1.0}, drop={"b"})


def test_rrf_rewards_agreement():
    s = S.rrf(["x", "y"], ["y", "z"])
    assert max(s, key=s.get) == "y"


def test_like_other_fields(bank):
    idx = S.Index(bank)
    res = idx.like("sparse-overcomplete-code", 5, other_fields=False)
    assert [r["slug"] for r in res] == ["fixed-basis-transform"]
    assert res[0]["shared_roles"] == ["sparse-represent-signal"]


def test_apply_rerank_puts_ranked_first_and_keeps_the_rest():
    out = S.apply_rerank('noise {"ranked": ["c", "x-not-in-list", "a", "c"]} noise', ["a", "b", "c", "d"])
    assert out == ["c", "a", "b", "d"]


def test_apply_rerank_fails_loudly_without_json():
    with pytest.raises(ValueError):
        S.apply_rerank("I cannot rank these", ["a"])


def test_rerank_prompt_hides_fused_order(bank):
    idx = S.Index(bank)
    p = S.rerank_prompt(idx, "q", ["sparse-overcomplete-code", "fixed-basis-transform"])
    assert "`sparse-overcomplete-code`" in p and "- Input: signal" in p and '{"ranked"' in p


def test_cli_prompt_flag_outputs_agent_packet(bank, capsys):
    rc = S.main([str(bank), "search", "sparse coefficients", "--type", "brick", "--prompt"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "Candidate bricks" in out and "`sparse-overcomplete-code`" in out
