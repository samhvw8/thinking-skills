# Cross-Disciplinary Cutting Lenses

Pick 2–3 lenses that cut across **different axes** of the target so you never get one monolithic decomposition.

## 1. Eight Universal Lenses (`cut: <lens>`)

| Lens slug | Question it asks | Typical parts exposed |
|---|---|---|
| `mechanism` | What physical, causal, or logical steps turn input into output? | Amplifier, latch, threshold, damper, filter |
| `cost-or-energy` | Where does energy, money, latency, or attention get spent or stored? | Activation barrier, dissipation sink, passive store, fixed overhead |
| `control-boundary` | What decides when a state switches, stabilizes, or resets? | Upper/lower trigger, deadband gap, sensor, reset pulse |
| `information-flow` | What signals, beliefs, or early warnings travel, lag, or drop? | Leading indicator, noisy proxy, compression bottleneck, memory trace |
| `incentive-or-risk` | Who bears the downside, holds leverage, or resists change? | Insider barrier, moral-hazard buffer, commitment device, exit penalty |
| `failure-mode` | How does the thing degrade, chatter, lock in, or collapse? | Runaway loop, oscillation edge, brittle single-point cutoff, scarring |
| `lifecycle-phase` | What happens before trigger, during transition, and during recovery? | Pre-tipping drift, snap transition, post-shock persistence, reset cost |
| `composition` | How are pieces ordered, nested, gated, or paired? | Cheap-before-strong gate, parallel redundancy, double-negative toggle |

## 2. Single-Brick Mutation Probes

Apply these to one sub-brick (not the whole concept):
- **`remove`:** What collapses or simplifies if we delete only this brick?
- **`invert`:** Flip its objective or direction (for example: turn an unwanted trap into an intentional shield).
- **`swap`:** Keep the role, replace the mechanism with a twin from another field.
- **`add-gate`:** Insert a cheap sensor or early-warning check directly upstream of this brick.

## 3. Worked Example: Cutting **Hysteresis** Across 3 Lenses

- **`cut: mechanism`**
  - `amplify-small-pushes` (Positive feedback: small offset drives toward extreme; `fails_when:` unbounded saturation burns out the medium).
  - `hold-dual-equilibria` (Bistable basins separated by unstable ridge; `fails_when:` middle state is required).
  - `trigger-abrupt-snap` (Fold threshold where one basin vanishes; `fails_when:` smooth proportional tracking is needed).
- **`cut: cost-or-energy`**
  - `pin-state-barrier` (Coercivity / switching barrier; `fails_when:` noise exceeds barrier height).
  - `dissipate-reversal-loss` (Irreversible energy/friction lost per loop cycle; `fails_when:` zero-loss reversibility is required).
  - `store-passive-memory` (Remanence at zero external input; `fails_when:` continuous upkeep like ATP turnover is still needed).
- **`cut: control-boundary`**
  - `separate-on-off-thresholds` (`Vt+ != Vt-`; `fails_when:` rapid reversible shutoff at one strict line is legally or clinically required).
  - `absorb-boundary-noise` (Deadband gap preventing chatter; `fails_when:` slow drift inside the gap goes undetected).
  - `apply-reset-shock` (Overshoot reverse pulse to escape lock-in; `fails_when:` the system cannot survive a deep temporary reversal).
