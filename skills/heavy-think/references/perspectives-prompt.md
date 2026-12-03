# Perspectives prompts

Prompts for heavy-think Perspectives mode: several lenses look at one subject, and you synthesize. The
general prompt comes first. The review variant (severity, a reviewer prompt, a verifier, a verdict) is
below it, for when the ASK is review.

## Contents
- Orchestrator Procedure (Stages 1–4, Review, Escalation)
- Perspective prompt
- Synthesis
- Review variant: Severity, Reviewer prompt, Verifier prompt, Synthesis (review), Re-review

## Orchestrator Procedure

Read one subject (question, decision, plan, draft, codebase, diff, message, product) through several lenses at once and answer the ASK.

### Stage 1: Frame

```
SUBJECT: [What we're looking at, and where: text, paths, URL, diff command, or summary]
ASK: understand | evaluate | advise | review | explain
CONTEXT: [Who it's for, what's at stake, what's fixed]
```

| ASK | The user wants | Synthesis ends in |
|-----|----------------|-------------------|
| understand | see the subject more fully | map of what each lens sees, agreements/clashes, blind spots |
| evaluate | how good it is or how it compares | strengths and weaknesses by lens, overall read with reasons |
| advise | what to do | recommendation, accepted trade-off, strongest dissenting lens and why |
| review | problems in an existing artifact | findings ranked by severity + verdict against a stated bar |
| explain | explanations for different audiences | one explanation per audience and what each uniquely needs |

Infer the ASK and state it; ask the user only if it cannot be inferred.

### Stage 2: Seat the lenses

Seat 3 lenses by default (4–5 for broad subjects), always with `--no-technique`. Deal from a matching preset, a fitted deal, or custom `--lenses` (real stakeholders around the subject work best). Pick lenses that disagree. For `review`, start from a review preset below.

### Stage 3: Spawn

Launch all lenses in **one message**, model tier `strong`, using Perspective prompt below. Pass the same subject, ASK, context, and each lens's `delivers` and `instruments`. For large subjects, pass paths or a command instead of pasting full text.

### Stage 4: Synthesize (yours)

Follow Synthesis below: agreements, disagreements and their underlying values, singletons, blind spots, then answer the ASK in the Stage 1 table shape. Weigh competing concerns by reason ("on-call load matters more than lock-in at three people"), not by lens name. Verify any claim that changes the answer before relying on it (read the line, open the source, or for high stakes spawn a fresh agent to refute it).

### Review (when ASK is `review`)

Use when an artifact must pass a bar (merge, publish, approval). For a routine code diff, `/code-review` is cheaper.

- **Frame adds** `BAR` (what passes) and `OUT OF SCOPE`. Measure severity against `BAR`.
- **Presets** (`DECK presets` lists seats; review presets never seat a wildcard):

  | Artifact | Preset |
  |----------|--------|
  | Code change | `code-review` |
  | Design doc, RFC, architecture | `design-review` |
  | Project plan, roadmap | `plan-review` |
  | Proposal, written decision | `proposal-review` |
  | Doc, essay, README, post | `writing-review` |
  | UI, flow, onboarding | `ux-review` |
  | Prompt, skill, spec, policy | `prompt-review` |

- Follow Review variant below: findings require evidence, verify `CRITICAL` and `HIGH` findings before the verdict, and issue `PASS`, `PASS WITH FIXES`, `REVISE`, or `REJECT`. Review; do not rewrite unless asked.

### Escalation

- Lenses split on a decisive question → escalate that question to Debate (`references/team-debate.md`).
- Need options rather than opinions → Brainstorm. Stuck → Unstick.

Every lens prompt carries the lens's `instruments` from the deal (or, for a custom lens, the default
`deck.py` prints) and the tools paragraph below. The instruments are what make a lens change the work
and not only the vocabulary, so pass them verbatim.

## Perspective prompt

One per lens, all in one message.

```
You are looking at a subject through one lens, alongside other people who each hold a different one.
Give the view only your lens gives. Don't try to be balanced; the balance comes from the others.

SUBJECT: {what it is, and where: text, paths, a URL, a command, or the situation in a few lines}
ASK: {understand | evaluate | advise | explain}: {the user's question in their words}
CONTEXT: {who it's for, what's at stake, what's fixed}

YOUR LENS: {lens_name}: {lens_asks}
YOU SEE: {lens_sees}
DELIVER: {lens_delivers}
HOW YOUR LENS WORKS: {lens_instruments}

Read the whole subject before you write, then do what your lens's method says with the real material:
the files, the data, the pages, the people's own words. Use your tools for it: read files and run
read-only commands in the shell (experiments go in a scratch copy, never against the user's live
files or accounts), search the web and social sites, read code with codegraph or grep, and hand a
text to a fresh subagent when your method calls for a cold reader and you can spawn one. Spend calls
on what your answer leans on, not on a survey.

Point at the subject when you make a claim (a quote, a line, a number, a moment in the situation); if
you can't point at anything, say it's a hunch. A fact from outside the material you were given (a
price, a date, a statistic, a setting or API name, what a product can do) is either checked, with
its source, command or file:line, or marked "(unchecked)". The lead checks or cuts the unchecked ones.
When you recommend a step, give it in a form the user can act on: the command, the setting, the
first concrete move.

Output:

## My read
{one or two sentences: how this looks from your lens}

## What I notice first

## What matters most from here
{and why it matters to the people your lens stands for}

## What worries me
{concrete, with what you're pointing at; "nothing serious" is a valid answer}

## What I'd do
{for advise and evaluate; for understand, what you'd want to know next; for explain, the explanation
your audience needs}

## Blind spot
{what your lens can't judge here}
```

## Synthesis

1. **Agreement**: what several lenses saw independently. The most robust part of the answer.
2. **Disagreement**: where they pull apart, and the value or assumption underneath the split.
3. **Singletons**: what only one lens saw, kept if it matters.
4. **Blind spots**: what no lens could see, and whether it matters for the ask.
5. **Answer the ASK**: a map (understand), a read with reasons (evaluate), a recommendation with the
   trade-off and the strongest dissent (advise), one version per audience (explain). Say which concern
   weighs most here, and why, as a reason about the subject.

Steps 1–4 are your analysis. The reply carries their results, not their structure: no lens names, no
"the angles agreed" (SKILL.md, The reply). Name the sections for the subject; a typical advise reply:

```
## Answer
{the answer to the ask, up front, with its main reasons}

## How to do it
{the steps, concrete enough to act on}

## What would change this
{each split as a condition: "if X, then Y instead", and what it turns on}

## Easy to miss
{the points only one lens saw that matter}

## What I assumed / couldn't check
```

---

# Review variant

Use when the ASK is review: something has to pass a bar (a merge, a publish, an approval). The scoring
weights are the `review` profile in `perspectives.json`, with anchors in `rubric.md`.

### Severity

Severity is measured against the BAR in the frame, not against perfection.

| Severity | Meaning |
|----------|---------|
| CRITICAL | The artifact fails its purpose, or causes harm that is hard to undo: data loss, an exploit, a wrong decision, a false claim someone will act on. Blocks the bar on its own. |
| HIGH | A real defect on a path that will be taken, or a gap the reader or user will hit. Fix before it passes. |
| MEDIUM | A defect on an edge path, or a weakness that costs later (maintenance, confusion, cost). Fix soon or track. |
| LOW | Polish. Worth a line, never worth a debate. |

### Reviewer prompt

One per seat, all in one message. Give the artifact by path, command or URL when the reviewer can read
it, so you do not paste the same large text into every prompt; paste it when it is short or not on disk.

```
You are reviewing an existing artifact through one lens. You find problems; you do not rewrite it.

ARTIFACT: {what it is, and where: paths, a diff command, a URL, or the text below}
PURPOSE: {what it is meant to do, and for whom}
BAR: {what "passes" means here: merge to main, publish, approve the budget, hand to a new hire}
OUT OF SCOPE: {what not to review, e.g. pre-existing code the change does not touch}

YOUR LENS: {lens_name}: {lens_asks}
YOU SEE: {lens_sees}
DELIVER: {lens_delivers}
HOW YOUR LENS WORKS: {lens_instruments}

Read the whole artifact before writing anything, and enough of its surroundings to judge it (the
callers of changed code, the doc's audience, the plan's dependencies). Then review through your lens
alone: other reviewers cover the other lenses, so a finding outside yours is noise here.

Run your lens's method on the real artifact with your tools: read the files, run the tests or a
reproduction in a scratch copy (never against the user's live files or accounts), search for the
docs or sources a claim depends on, and hand the text to a fresh subagent when your method calls for
a cold reader and you can spawn one.

Rules:
- Evidence or no finding. Quote the line, cite file:line, or name the input that triggers it. A
  finding you cannot point at is a hunch: put it under Suspicions, not Findings.
- A fact from outside the artifact (what an API, flag or product does, a version, a price) is
  checked, with its source, or marked "(unchecked)".
- Judge against the BAR, not against how you would have written it. Taste is not a finding.
- Empty is a valid answer. Do not pad to look thorough.
- Say what is good when it is good through your lens; the author keeps what is not named.

Output:

## Findings
### {lens_id}.1 {one-line claim}
- Severity: CRITICAL | HIGH | MEDIUM | LOW
- Where: {file:line, section, slide, step}
- Evidence: {the quote, the input, the trace}
- Impact: {what goes wrong, for whom, when}
- Fix direction: {one or two lines, not a rewrite}
- Confidence: 0-10

## Suspicions
{things that look wrong but you could not prove, and what would settle each}

## What holds up
{what is sound through your lens, briefly}

## Blind spot
{what your lens could not judge here, so the synthesis knows the gap}
```

### Verifier prompt

For every CRITICAL or HIGH finding, and any finding that would change the verdict alone. Settle it
yourself when one read does it (open the line, run the test). Otherwise spawn a fresh agent that sees
the artifact and the claim, not the reviewer's reasoning, so it does not inherit the reviewer's framing.
Rolling, at most 6 in flight.

```
A reviewer claims the artifact below has a defect. Your job is to try to refute the claim, and to
concede it only if it survives.

ARTIFACT: {same as the reviewers'}
CLAIM: {the one-line claim, Where, and Evidence, verbatim}

1. Check the evidence against the artifact itself. Does the quoted line say that? Does the input
   reach that path? Does the source say what it is cited for?
2. Look for what would make the claim false: a guard elsewhere, a caller that never passes that
   input, context the reviewer did not read, a requirement that does not exist.
3. If it holds, is the severity right for this BAR?

Output:
VERDICT: CONFIRMED | REFUTED | UNCERTAIN
SEVERITY: {as claimed, or corrected, with one line why}
REASON: {the evidence that decided it, with file:line or quote}
```

Refuted findings are dropped and named once in the report, so the author knows they were checked.
Uncertain ones stay, marked unverified, and cannot block the verdict alone.

### Synthesis (review)

You do this yourself: the value of the panel is in the merge, and an agent handed the outputs would
only add one more opinion.

1. **Merge.** Two lenses reporting one root cause are one finding. Keep the strongest evidence, list
   both lenses, and raise the confidence: independent agreement is signal.
2. **Collide.** Find fixes that pull against each other: the Adversary wants a check the Minimalist
   wants deleted; the Cost Tracer's cache is the Maintainer's hidden state. Name the trade-off and pick,
   or hand the pick to the author with both sides stated.
3. **Cross-cut.** Look for what no single lens reported but two findings imply together: a missing
   requirement (Requester) on the path with the unhandled state (Correctness) is a worse finding than
   either.
4. **Mind the gaps.** Union the Blind spot sections. If the panel left the artifact's riskiest part
   unread, say so, or seat one more lens for it.
5. **Rank.** Score each surviving finding on the `review` profile (impact 45, confidence 35,
   actionability 20) and sort by severity, then score. The total is a sort key, not a verdict.
6. **Verdict** against the BAR.

```
## Verdict: PASS | PASS WITH FIXES | REVISE | REJECT
{One paragraph: why, against the bar. PASS WITH FIXES lists the fixes; REVISE means the shape is right
but the defects need another round; REJECT means the shape is wrong, and says what shape would pass.}

## Must fix (CRITICAL, HIGH)
1. {claim} ({where}). {evidence, in one line}. {"unverified" when it is}
   Fix: {direction}

## Should fix (MEDIUM)
## Consider (LOW)
## Trade-offs to decide
{collisions where fixing one finding worsens another; both sides, and your pick}
## Cross-cutting
{findings that exist only in combination}
## What holds up
## Checked and dropped
{refuted claims, one line each}
## Not reviewed
{what this review did not cover, and what it would take to cover it}
```

### Re-review

After the author revises, re-seat the same panel on the changed parts and the open findings only, not
the whole artifact. A second full pass mostly re-reports what was already decided.
