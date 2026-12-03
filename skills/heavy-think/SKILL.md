---
name: heavy-think
description: "Multi-agent thinking orchestrator: classifies a hard problem and runs parallel sub-agents (or a live team) on it, then synthesizes. Modes: brainstorm, perspectives (look at anything through several lenses to understand, evaluate, advise, explain or review it), solve (verifiable answers), decompose, unstick (reframe when stuck), debate (live, on a live-team transport from the harness map, or written rounds without one). Use when the user asks for heavy thinking, a deep brainstorm, multiple perspectives or opinions on something, a review or critique, a decomposition, a pressure-test, or says they're stuck — strategic decisions, hard technical problems, high-stakes calls. Not for simple lookups, mechanical tasks, clear next steps, or implementation work."
---

# Heavy Think

Classify the problem, run the matching multi-agent mode (or reason inline for Analyze), and synthesize the result yourself.

- **Harness:** This skill names capabilities and model tiers (`strong`, `session`, `fast`). Map them to Claude Code, opencode, or omp in `references/harness.md`.
- **Live team vs subagents:** Use a live team (`references/harness.md`, `references/live-protocol.md`) when agents must respond to each other (debate, collaborative brainstorm, hand-offs). Use parallel sub-agents otherwise.

## Dispatch

If you can answer well in 30 seconds without agents, answer directly. Otherwise classify the signal and run that mode. Ask the user only when the mode is genuinely ambiguous.

| Signal | Mode | Pattern | Cost vs plain answer |
|--------|------|---------|----------------------|
| "What should we..." / "what are the options" / subjective question | **Brainstorm** | Parallel lenses generate → collide → synthesize | ~5–9x (3–5 agents); +K per cross-pollinate wave |
| "Multiple perspectives" / "what am I missing" / "opinions" / "evaluate" / "review" | **Perspectives** | Parallel lenses read subject → agree / clash / blind spots → answer ASK | ~5–9x (3–5 agents), plus verifiers for review |
| Verifiable answer exists (math, logic, algorithm) | **Solve** | Parallel solution paths → deliberate → verify | ~K+1x one solve |
| "How do we break this down" / too big to tackle | **Decompose** | Parallel decomposition strategies → best structure | ~5–9x (3 agents) |
| "I'm stuck" / every option feels wrong / going in circles | **Unstick** | Parallel reframes → frame that unlocks movement | ~5–9x (3 agents) |
| "Debate this" / "pressure-test" / "argue both sides" / high-stakes adversarial rigor | **Debate** | Named debaters argue live → moderate → synthesize | Highest: live team over rounds |
| Needs one careful line of reasoning, not multiple perspectives | **Analyze** | Reason through it yourself, no agents | 1x |

For **Debate**, go straight to [Escalation: Agent Debate](#escalation-agent-debate); never simulate it inline.

## The reply (every mode)

- **Write as one expert, not a process report.** Omit agents, lenses, angles, rounds, and red teams unless the user asks how you worked. Turn agreement into firm statements and splits into conditions ("if X, do A; otherwise B").
- **Synthesize yourself.** Never delegate synthesis or paste raw agent lists.
- **Meet the plain-answer floor first, then add non-obvious findings.** Technical work: give a runnable command, query, or config line for every recommended step (no unrequested implementation code). Brainstorm: list every distinct idea worth keeping one line each and grouped, plus developed top picks. Decisions: state the call, what would flip it, and first steps.
- **Verify every specific before it reaches the reply.** Treat agent claims (flags, settings, commands, APIs, prices, versions, dates, stats, product limits) as leads. Check them directly (run it, read `--help`, open docs/source); if you cannot check, cut it or mark what to verify inline on that line.
- **Keep rubric scores internal.** Rank with `references/rubric.md`, then explain the order in words. Never print 0–100 score tables unless asked.
- **Lead with the answer and earn length.** Cut restated points, unrequested background, and long examples.
- **Keep caveats anchored.** State assumptions in 1–2 lines up front and place any "unverified" note next to its claim.

## The deck

`DECK` stands for `python3 "$SKILL_DIR/deck.py"`, where `SKILL_DIR` is this skill's folder (Claude Code sets `${CLAUDE_SKILL_DIR}`; never use a fixed install path).

```bash
DECK presets                                                                  # list presets and rubrics
DECK deal --members 3 --preset <id> --no-technique --question "<the problem>" # judging/deciding: lenses only
DECK deal --members 5 --preset <id> --question "<the problem>"                # ideation: lens + technique
DECK deal --members 4 --lenses "operator; maintainer; EU regulator: Would this pass a GDPR review?"
```

- Always pass `--question` so the dealer fits and ranks seats. Surface any `deck warn:` line to the user.
- Pass `--no-technique` for decisions, reviews, and technical problems; use techniques for ideation only.
- Pass every card field verbatim (`lens`, `delivers`, `instruments`, and `technique` when dealt). Add missing domain stakeholders via `--lenses "Name: question"`.
- Full card schema and dealer rules: `references/deck.md`.

## Agents and their tools

Spawn parallel agents in **one message** at model tier `strong` (at most 6 in flight). Tell agents to ground claims with their tools (read files, run read-only commands, search code/web, mark unchecked outside claims `(unchecked)`), pass paths or commands rather than pasting huge subjects, and state what they must not touch (live files, accounts, external sends/publishes).

## Modes

Read the mode's reference file before spawning agents.

- **Brainstorm (`references/brainstorm-agent-prompt.md`):** Frame `PROBLEM`/`CONSTRAINTS`/`SUCCESS`/`MODE` (`scan` 3 agents | `deep` up to 5), deal 3–5 colliding lenses, spawn in parallel, optionally run a Stage 3b ring cross-pollinate wave, synthesize (Map → Collide → Surprises → Second-order cascade → Score internally on `references/rubric.md` → Converge with full grouped idea set), and optionally stress-test (Red Team / Pre-Mortem). Escalate to `/council full` (`../council/SKILL.md`), live Team Brainstorm (`references/team-brainstorm.md`), or a swarm (`agent-ops`).
- **Perspectives (`references/perspectives-prompt.md`):** Frame `SUBJECT`/`ASK` (`understand` | `evaluate` | `advise` | `review` | `explain`)/`CONTEXT`, seat 3–5 disagreeing lenses with `--no-technique`, spawn in parallel, synthesize to the ASK shape. For `review`, add `BAR` and `OUT OF SCOPE`, deal a review preset (`code-review`, `design-review`, `plan-review`, `proposal-review`, `writing-review`, `ux-review`, `prompt-review`), require evidence, verify `CRITICAL`/`HIGH` findings, and issue `PASS`, `PASS WITH FIXES`, `REVISE`, or `REJECT` (for routine diffs, `/code-review` is cheaper).
- **Solve (`references/solve.md`):** Spawn K independent solvers (3, or 5 for high stakes) when confidence is below ~70% on verifiable math/logic/algorithms; deliberate over their chains, verify by execution where possible, and return the final answer.
- **Decompose (`references/decompose-prompt.md`):** Frame `PROBLEM`/`WHY HARD`/`GOAL`, pick 3 strategies via `DECK decompositions --question "<problem>"`, spawn 3 agents, and synthesize (overlay, conflict, blind spots, compose).
- **Unstick (`references/unstick-prompt.md`):** Frame `PROBLEM`/`WHY STUCK`/`TRIED`, pick 3 reframes via `DECK reframes --question "<why stuck>"` (up to 5 for deep stuckness), spawn agents to reframe only (not solve), and synthesize the frame that makes the next step obvious.
- **Analyze:** No agents. Work through one careful line of reasoning with self-revision.

## Escalation: Agent Debate

Escalate when parallel synthesis hits irreconcilable positions, low confidence, high stakes, or an explicit request to debate/pressure-test. State: `"Escalating to debate because [reason]."`

- **Live (preferred):** Run `/debate` or follow `references/team-debate.md` on a live-team transport (`references/harness.md`). Use `DECK debates` for formats and rules.
- **Fallback (no live-team transport):** Run the written round protocol in `references/team-debate.md` (positions → challengers → optional defenses, relayed by you).
- Cap at 2 rounds, model tier `strong`, and write the surviving position and its conditions under [The reply](#the-reply-every-mode).

## Chaining modes

State chains up front (e.g., `"I'll decompose first, then brainstorm on the hardest piece."`).

| Chain | When |
|-------|------|
| Unstick → Brainstorm | Stuck on direction → unblock, then explore options |
| Decompose → Brainstorm / Solve | Big problem → break down, then ideate or solve per piece |
| Brainstorm → Solve / Perspectives | Explore options → verify winner rigorously or test how stakeholders read it |
| Unstick → Decompose | Can't see structure → reframe, then break down |
| Perspectives → Brainstorm | Current answer is broken → generate alternatives |

## References

- `references/harness.md`: capability/tier map (Claude Code, opencode, omp) and no-subagent fallback
- `references/live-protocol.md`: shared live-team board, turns, duels, and member protocol
- `references/deck.md` & `references/perspectives.json`: card fields, `deck.py` commands, dealer rules, deck data
- `references/brainstorm-agent-prompt.md`: Brainstorm procedure + standard, cross-pollinate, and stress-test prompts
- `references/perspectives-prompt.md`: Perspectives procedure + perspective, review, verifier, and synthesis prompts
- `references/decompose-prompt.md`: Decompose procedure + agent prompt and synthesis shape
- `references/unstick-prompt.md`: Unstick procedure + reframe agent prompt
- `references/solve.md`: Solve protocol, solver prompt, and iteration limits
- `references/team-brainstorm.md` & `references/team-debate.md`: live-team council and debate playbooks (+ fallback rounds)
- `references/rubric.md`: `creative`, `decision`, and `review` scoring profiles
- `references/compute.md`, `references/tensions.md`, `references/landscape.md`, `references/paper-details.md`: background analysis and methodology
