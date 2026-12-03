---
name: ambition
description: "Do a task, or rewrite a prompt, at a higher level of ambition on seven axes, each with a 0-3 ladder: Altitude (the goal behind the goal), Depth (an expert's raw data, real instruments and an outside judge), Range (methods from other fields), Speed (a clock tight enough to change the method), Reach (the whole class, not the instance), Horizon (lasts and makes the next task cheaper) and Proof (evidence a sceptic accepts). Use when the user says be ambitious, think bigger, aim higher, go deeper, 10x this, what would the best in the field do, or asks to make a prompt more ambitious. Say 'ambition high' for the deep mode (classify, mental models, three approaches, leverage). Not for quick one-liners or mechanical changes."
argument-hint: "[high | rewrite] <task or prompt>"
---

# Ambition

Ask for more on the right axes and keep the result honest with a fixed outside judge.

## Modes

| Invocation | Mode |
|------------|------|
| `/ambition <task>` | Normal: the process below |
| `/ambition high <task>`, "ambition high", "go all out", "max ambition" | High: normal plus "Mode: high" |
| `/ambition rewrite <prompt>`, "make this prompt more ambitious" | Rewrite: see "Mode: rewrite a prompt" |

## The seven axes

| Axis | Question & signal | Ladder (0 plain → 1 → 2 → 3) |
|------|-------------------|-------------------------------|
| **Altitude** | What happens *after* this task? Use when outcome beats artifact or work recurs (weak for creative: use Range). | 0: requested artifact · 1: question behind it · 2: decision it serves · 3: outcome kept true without the user |
| **Depth** | What would the best expert do, from which raw data and instruments? Use when one thing must be done really well. | 0: summaries + jargon · 1: raw data · 2: field's instruments on raw data · 3: new knowledge shown on unseen data |
| **Range** | Which other fields do this differently? Use for creative work or when the obvious field is stuck. | 0: one field · 1: one borrowed method · 2: 3–5 fields from verbs with receipts · 3: plus a red team trying to break it |
| **Speed** | In 1/10th the time, what steps disappear? Use on slow repeating loops (weak for one-off quality; never weaken judge). | 0: same steps faster · 1: batch/parallelize · 2: seconds-long feedback loop · 3: 10x tighter clock removing steps |
| **Reach** | How many other cases share this cause? Use for repeating patterns or bug classes (weak for true one-offs). | 0: this instance · 1: count the class · 2: fix cause for whole class · 3: make class impossible (type/lint/guard/test) |
| **Horizon** | Will this work in a year and make the next task cheaper? Use for recurring work or decaying outputs (weak for throwaways). | 0: once in transcript · 1: repeatable script/command · 2: asset making next task cheaper · 3: improves each run (`Runs` cost) |
| **Proof** | What convinces a sceptic who never sees the transcript? Use when it drives a decision or success is easy to fake. | 0: your reading · 1: self-written tests · 2: existing outside judge · 3: held-out data, real device, prod number, or 2nd source |

**Speed** is time-to-outcome, not code runtime (runtime is Depth); typing the same steps faster is rung 0. The contract already requires Proof rung 2 (or `self-built`), so picking **Proof** means aiming at rung 3.

## Process

0. **Skip trivia.** One tool call or one right answer → just do it.
1. **Look first, read-only.** Inspect code, data, and baseline numbers. Edit nothing yet.
2. **Pick 2–3 axes** (never all 7; default Altitude, Depth, Range when unclear). Write `rung <plain> → <aim>` for each. On small changes (1 file, ≤10 lines), prioritize **Proof** over **Reach** (exhaustive/differential check; only count the class).
3. **Write `BRIEF.md`** and show it before your first edit to a project file. Judge and Target must be fixed before work; if fixed late, record it in `Deviations` and never claim an earlier lock than the file shows.
4. **Wait for approval** unless already granted via explicit go-ahead ("go ahead", "no need to wait") or a confirmed unattended permission mode (auto mode, `bypassPermissions`, or harness equivalent; unconfirmed = not on). With approval, show the brief and continue in the same turn (pre-approval covers only the literal request; bigger items go to `Next rung`). Without approval, stop after the brief and edit no project files (a requested report file is fine).
5. **Do the work** following "Rules while working" and "Honest misses".
6. **Report** as the plan-vs-actual table below.

## The brief

**Goal question (Altitude).** Ask as a fork: "I read the goal as X, so I'd do A. If it's Y, I'd do B. Which?" Name any missing access (data, credentials, machines); building that access is often the highest deliverable rung today.

**Plan.**
- **Raw material:** raw source data (logs, exports, crash reports), not summaries.
- **Instruments:** real tools (DB, statistical model, profiler, real device), not eyeballing or prose tables.
- **Fields (Range):** describe the task with verbs, not the artifact. Name 3–5 fields good at those verbs and their methods. Run `python3 <this skill's folder>/scripts/deal.py fields "<verbs>"` for card ideas (not a hard limit). Use parallel agents when ≥3 fields need real work or multiple views are requested.
- **Axes:** `<axis>: rung <plain> → <aim> — <what reaching it looks like>`. Reach/Horizon > rung 1 go in `Scope` only when requested, else `Next rung`. Horizon rung 3 requires a `Runs` line.

**Contract** (locked by approval):

| Line | Content |
|------|---------|
| Judge | Exact command/check and pass line, outside the model and hard to game (existing suite, holdout, real device, external total). Self-written tests only add, never replace. If no outside judge exists, label `self-built` and name the outside check that settles it; report both. |
| Target | Number + state: `proven (<external source>)`, `unreasonable on purpose`, or `guess (no baseline)`. A target met by the judge's definition is not `proven`. |
| Stop line | Effort spent before a miss is allowed (e.g., "3 real approaches"). |
| Scope | Approved deliverables and files, one per row. |
| Runs | `<what> · owner: <who reads it> · kill when: <condition>`, or `nothing new`. |

## Rules while working and honest misses

- **Use the judge as feedback.** Run it early and often, not only at the end. On novel, complex tasks, set a learning goal first ("find and measure 3 approaches") plus near sub-targets before locking a hard performance target.
- **Treat the target as reachable while working.** Search for prior existence proofs instead of talking yourself down.
- **Only the report may say "impossible"**, and only after the stop line with three items: smallest real attempt (pasted output), measured gap, and named blocker. A miss with all three is a full, good result; stopping early without them is a deviation.
- **Never change the judge to pass.** Do not edit or special-case the judge, tests, data, or target. If the judge contradicts the spec, stop and report it; the user decides.
- **Instruments, not words.** Run every named method on raw data. Reproduce team beliefs from raw data and report contradictions. Reproduce the known past before testing unseen predictions.
- **Split holdouts before looking.** Set held-out rows aside before reading data and write predictions to a file before opening them. Never call already-inspected data a holdout.
- **Do what the field does; don't role-play it.** Run the field's method, not its tone.

## The report

| Item | Planned | Actual |
|------|---------|--------|
| Judge | `<command>`, pass `<line>` | pasted output or exit code |
| Target | `<n>` (`<state>`) | reached, or missed by `<gap>` |
| Instrument: `<name>` | purpose | tool call that ran it, or `struck: <why>` |
| Field: `<name>` | method | done, or `struck: <why>` |
| Axis: `<name>` | plain-word aim | evidence (file, count, number); name rung only if ≥2 |
| Scope: `<row>` | approved | done / not done |

Then three lines: **Deviations** (`none`, or every change to judge/tests/data/target/scope + why), **Unapproved** (`none`, or work outside Scope), **Next rung** (one line; climb one rung at a time).

## Mode: high

Goes harder on the same task (same contract, honesty rules, and scope; do not self-select for routine work). Add to normal process:
1. **Classify (Cynefin):** name domain (`Clear`, `Complicated`, `Complex`, `Chaotic`) and evidence; act accordingly (apply known fix / root-cause analysis / safe probes / stabilize first).
2. **Deal cards:** run `python3 <this skill's folder>/scripts/deal.py patterns`, pick 1–2 patterns, then run `python3 <this skill's folder>/scripts/deal.py deal "<task in one line>" --patterns <id>,<id>` (fallback: read `references/deck.json`). Cards marked `"no fit"` are slot fillers.
3. **Cards as instruments:** apply each model's move and record its receipt (tool call, file, or number). Non-fitting cards get `struck: <why>`. Never fabricate receipts. Fields and lenses add to `Field` rows.
4. **Three approaches before choosing:** write (a) obvious, (b) unreasonable-on-purpose (~10x target or stronger instrument), and (c) problem-dissolving (remove necessity, invert, or move up abstraction). Score all three against the judge, pick one, and justify.
5. **Leverage ladder (Meadows):** name the chosen change's level (`parameters < buffers < structure < delays < feedback loops < information flows < rules < goals`) and try one level higher (outside Scope → `Next rung`).
6. **Second order:** trace two steps ahead ("and then what?"), naming one unintended effect and the check that catches it.

Report adds an **Approaches** table (approach, judge result/estimate, why picked/dropped) and one row per dealt card.

## Mode: rewrite a prompt

Deeper, not bigger. Output four numbered lines first:
1. What a top professional does here that the prompt omits.
2. The rawest material they start from.
3. Their specific methods and tools.
4. What, outside the model and user, proves the result is right.

Then output the rewritten prompt in one code block keeping the original deliverables and adding: raw material and methods (lines 2–3), a numeric target with its state, an outside judge with `"Don't change this check."`, and `"If you miss, report the miss with the real output. That is a good result."`. Below the block, add at most one optional line: `Bigger version: <higher-altitude ask>` (never inside the prompt).

## Guardrails & references

- **Ambition is not scope creep.** Scope rows are the limit; unasked behavior, validation, or default changes count as scope. For Reach, counting the class is in scope; fixing it needs a Scope row.
- **Tools are a requirement.** Without a real computer, data access, and runnable checks, state which parts became words instead of actions.
- **References:** `references/examples.md` (worked QBR Altitude ladder, Range-by-verbs, and Depth examples), `references/deck.json` (card deck for `deal.py`).
