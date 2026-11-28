# Frozen bake-off inputs (synthetic)

These files are the gold-free frozen inputs of the D6 model bake-off (D6 criteria note S2, sections 3.10, 3.13 and 4).

- `prompts/extraction-system.txt` and `prompts/extraction-user.txt`: the one extraction prompt set, used for single
  conversations, cap sessions and the warm-up.
- `prompts/probe-system.txt` and `prompts/probe-user.txt`: the reasoning-probe prompt.
- `prompts/repair.txt`: the repair wording sent after an output fails validation.
- `probe.json`: the 20 probe claims, each with 5 sources.
- `warmup.json`: the discarded warm-up conversation.

Everything here is synthetic. It was written fresh for the bake-off, never taken from the gold set, from real calls
or from the labelling guide's examples, and it carries no verdict labels. The probe sources describe invented facts
and are not evidence about the real world.

The seven files above are hashed in `INPUTS.sha256`, which is committed at the freeze after the project owner
approves them. A changed byte in any of them needs a new review and a new freeze. This README is not hashed and may
change without one.
