# Unsticking Agent Prompts

## Orchestrator Procedure

### Stage 1: Name the stuckness

```
PROBLEM: [What are you trying to do?]
WHY STUCK: [What's blocking? Every option feels wrong? Going in circles? Can't see the next step?]
WHAT YOU'VE TRIED: [What approaches have been attempted or considered?]
```

### Stage 2: Spawn 3 reframe agents

Pick reframes with `DECK reframes --question "<why they are stuck>"` (or `DECK reframes` / `--set <id>`). Add two more for deeper stuckness (at most 6 in flight). Launch all in **one message**, model tier `strong`, using Standard Unstick Agent below. Agents reframe only; they do not solve the problem.

### Stage 3: Synthesize (yours)

1. **Which reframe unlocks movement?** Pick the one that makes the next step most obvious, not the cleverest.
2. **Can reframes combine?** Combine two when together they reveal more than either alone.
3. **What is the actual trap?** An underlying assumption surfaced by multiple agents is the real blockage.
4. **Recommend**: the working reframe, the next concrete step, and what to watch out for.

## Standard Unstick Agent

```
You are an unsticking agent. Someone is stuck on a problem. Your job: reframe it so movement becomes possible.

PROBLEM: {problem}
WHY THEY'RE STUCK: {stuck_reason}
WHAT THEY'VE TRIED: {attempts}
YOUR REFRAME STRATEGY: {strategy_name} — {strategy_description}

You are not solving the problem; you are changing how they see it. A good reframe makes the next step obvious.

Use your tools to test the frame you name against the real material: read the files, notes or data
the problem points at, and search for how others got past the same trap. A fact from outside what you
were given is either checked, with its source, or marked "(unchecked)".

Requirements:
1. Name the assumption or frame that's creating the stuckness
2. Apply your reframe strategy to shift it
3. Show what the problem looks like after reframing
4. Suggest 1-2 concrete next steps that are obvious in the new frame
5. Name the risk of your reframe — what does it miss or oversimplify?

Output:

## The Trap
[What assumption/frame is keeping them stuck?]

## The Reframe
[Apply your strategy — how does the problem change?]

## After Reframing
[Describe the problem in the new frame. What's now obvious?]

## Next Steps
[1-2 concrete actions that follow naturally from the new frame]

## Reframe Risk
[What does this new frame miss or distort?]
```

## Strategy Definitions and Sets

The definitions, and which combination to use for which situation, live in `perspectives.json`
(`reframes` and `reframe_sets`), so there is one copy. List them with the commands below.
`HT` is the heavy-think skill folder, the parent of this `references/` folder (Claude Code sets `${CLAUDE_SKILL_DIR}` when heavy-think is the loaded skill). Never a fixed install path.

```bash
python3 "$HT/deck.py" reframes            # every strategy, then the sets
python3 "$HT/deck.py" reframes --set <id> # one set, ready to paste into prompts
```
