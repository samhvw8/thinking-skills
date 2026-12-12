---
name: brick-cut
description: "Decompose any concept, mechanism, system, paper, workflow, business model, or artifact into reusable job-named Lego bricks across multiple lenses (`cut: <lens>`), with field-neutral structural signatures (`role`, `Input`, `Output`, `Objective`, `Constraint`, `fails_when`), arrangement bricks, and distant-field recombination hooks. Standalone and bank-free; also serves as the shared cutting primitive for `concept-atlas`, `idea-bank`, `idea-mine`, `idea-forge`, and `co-read`."
---

# Brick Cut

Slice any concept, method, or system into reusable Lego bricks by the **job each piece does**, across **multiple lenses**, so individual parts can move cleanly into unrelated fields.

## Core Rules

1. **No fixed atom:** Never label a brick final or indivisible. Slice as deep as today's question needs; a later lens or deeper zoom can always cut any brick into smaller `parts`, or bind several bricks into a larger whole.
2. **Level-2 drill-down & stopping rule:** Start with Level-1 cuts (3–5 macro jobs per lens). Whenever a Level-1 brick bundles 2+ distinct failure modes or independently swappable mechanisms, cut it one level deeper into 2–4 Level-2 atomic sub-bricks. Stop splitting once a sub-piece loses an independent `fails_when` or cross-field twin (never split into pure implementation plumbing such as "parse tokens" or "serialize JSON").
3. **Multi-lens cuts (`cut: <lens>`):** Always cut through **2–3 distinct lenses** (see [references/lenses.md](references/lenses.md)). A second lens never overwrites the first; keep each cut beside the others, because different lenses expose different reusable pieces.
4. **Name by job, not home-field identity:** Use verb-phrase role slugs (`reject-boundary-noise`, `allocate-scarce-capacity`, `detect-resilience-loss`), never implementation labels (`schmitt-trigger`, `reward-model`).
5. **Arrangements are bricks too:** How parts wire together (`gate-before-loop`, `cheap-check-before-strong-check`, `double-negative-toggle`) is its own cuttable, swappable brick.
6. **Bank-compatible, bank-free:** Align field names (`cut`, `parts`, `names`, `Input`, `Output`, `Objective`, `Constraint`, `fails_when`) with `idea-bank` when present, while staying read-only and standalone whenever no bank is used.

## Workflow

### Step 1: Bound the Target and Pick 2–3 Lenses
- Name the unit being cut in one neutral sentence.
- Choose 2–3 contrasting lenses from [references/lenses.md](references/lenses.md) (for example: `mechanism`, `cost-or-energy`, `control-boundary`, `incentive-or-risk`, `information-flow`, `failure-mode`).

### Step 2: Cut Each Lens into Level-1 and Level-2 Sub-Bricks
For each lens (`cut: <lens>`), produce 3–5 Level-1 parts (and 1 arrangement brick if topology matters), then drill any bundled Level-1 brick into 2–4 Level-2 atomic sub-bricks (stopping before pure implementation plumbing):
- **`slug`:** verb-phrase role (`<verb>-<object>`).
- **`Input -> Output`:** what enters and leaves this piece alone.
- **`Objective & Constraint`:** what it optimizes and under what limit.
- **`fails_when`:** the concrete condition where this brick breaks.
- **`children` (when bundled):** 2–4 finer atomic sub-bricks that each keep an independent `fails_when` and cross-field twin.
- **`math / invariant` (optional):** one-line relation if exact.

### Step 3: Attach Distant-Field Twins and Single-Brick Mutations
For the sharpest sub-bricks (not only the whole unit):
- **Distant-field twin:** name 1–2 unrelated fields that use *this exact sub-brick* under another name, plus where that analogy breaks.
- **Single-brick probe (`remove`, `invert`, `swap`, `add-gate`):** one concrete mutation on *that single piece* and what new idea or failure it surfaces.

### Step 4: Output Format
Return one clean section per `cut: <lens>` plus a short **Recombination Picks** block listing the 2–3 most transferable sub-bricks and their `fails_when` edges. If the caller is filing into `$IDEA_HOME` via `idea-bank`, format `parts` directly as `{ to: <slug>, how: split, cut: <lens> }`.
