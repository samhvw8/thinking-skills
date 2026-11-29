# Skill Eval Rules

- **Blind LLM judges decide "better"** (arm names stripped, each pair shown in both orders, counted only when both orders agree). Never self-judge.
- **A fix is its own arm:** run on held-out tasks it was not tuned on; keep only if it wins more counted pairs than it loses.
- **Do not score the feature itself:** judge shared output with feature marks masked, report feature rows apart, include a same-arm noise floor, and report judges' verdicts and reasons (see `prompt-architect` skill step 6).
