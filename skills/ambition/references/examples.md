# Ambition Worked Examples

## Altitude ladder: quarterly business review (QBR)

Climb one rung at a time, and stop where the user wants to stop.

- **Rung 0:** Fill in the template's numbers.
- **Rung 1:** "Tell me what changed this quarter, why, and what we should do about it." Use all raw data available.
- **Rung 2:** "Find the three most urgent decisions and draft options for each, with arguments for and against."
- **Rung 3:** "The review exists so leadership catches problems early and moves money and people. Design a better way than a quarterly deck. Show from our history that it would have caught things sooner. Run it beside the current one for a quarter."

**Code example:** "fix this crash" (Rung 0) → "keep the app crash-free" (Rung 3). Rung 3 usually runs without the user, so it belongs in the `Runs` line with an owner and a kill condition.

## Range in practice: QBR by verbs

Describe the task with verbs, not the artifact name:
- Not "a deck".
- Instead: "make busy people believe a cause-and-effect story and decide in 30 minutes".

Ask: "If this had to be extraordinary, who would humanity bring in?"
- **Analyst** — raw data reconciliation and variance attribution.
- **Journalist** — second-source verification of claims.
- **Editor** — structural cut so every paragraph serves the decision.
- **Motion designer** — visual pacing for a 30-minute read.
- **Red team (short seller + forensic accountant)** — adversarial thesis and Benford/anomaly checks.

Do what each field *does* (an editor's cut, a forensic accountant's Benford test, a journalist's second source), not its voice.

## Depth in practice: challenging beliefs and unseen data

- **Challenge beliefs:** If the team believes "churn is an onboarding problem", try to reproduce that claim from raw logs/exports. Report if the data contradicts it.
- **New knowledge:** First reproduce the known past from raw logs (e.g., simulate last year). Then find a blind spot and test whether it predicts held-out data you have not seen.
