# Frozen bake-off inputs and the gold freeze

These files are the frozen inputs of the D6 model bake-off (D6 criteria note S2, sections 3.10, 3.13 and 4) and the
freeze on the gold set that goes with them (S2, sections 3.12 and 11, items 1 and 6).

- `prompts/extraction-system.txt` and `prompts/extraction-user.txt`: the one extraction prompt set, used for single
  conversations, cap sessions and the warm-up.
- `prompts/probe-system.txt` and `prompts/probe-user.txt`: the reasoning-probe prompt.
- `prompts/repair.txt`: the repair wording sent after an output fails validation.
- `probe.json`: the 20 probe claims, each with 5 sources.
- `warmup.json`: the discarded warm-up conversation.
- `cap-sessions.json`: the four cap sessions of the gold set v1.0, each the ids of the conversations it joins, in
  join order.
- `EXPECTED-FREEZE.json`: the gold version, the gold manifest and every freeze hash, in the shape the run manifest
  stores them.

The seven input files are synthetic. They were written fresh for the bake-off, never taken from the gold set, from
real calls or from the labelling guide's examples, and they carry no verdict labels. The probe sources describe
invented facts and are not evidence about the real world. The two freeze files are built from the gold set v1.0 by
the command line's `freeze gold`; they hold ids, file names, format and version tags and hashes only, with no
conversation text and no label.

The seven input files are hashed in `INPUTS.sha256`, which was committed at the inputs freeze after the project
owner approved them. A changed byte in any of them needs a new review, a new `INPUTS.sha256` and new freeze files
from `freeze gold`, and so does a new gold version. `freeze gold --check-only` rebuilds the two freeze files from
the gold set and the inputs and compares them byte for byte. This README is not hashed and may change without one.
