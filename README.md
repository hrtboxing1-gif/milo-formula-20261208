# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hrtboxing1-gif/milo-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hrtboxing1-gif/milo-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

An entry for the make.fun bounty "Scene-Locked: The Milo Animation
Formula" ($2, free entry). The brief: a formula that makes AI animation
video of Milo the Orange Cat and the Rain Lantern hold character, sound
and visual quality scene after scene — a prompt template, a workflow,
the tool chain with settings, and the scene-by-scene application from
the first rainy street to the lantern's glow. The sealed gate allows
1–1000 characters.

## The formula

```
FORMULA: Milo the Orange Cat and the Rain Lantern. CHARACTER LOCK: Milo=small orange tabby, big green eyes, blue knitted scarf. Sheet: front/side/back + 3 expressions. Seed 42 fixed. Ref image milo.png in every prompt. PROMPT TEMPLATE: '[STYLE] Pixar-style 3D, soft warm light, 9:16, 24fps | [CHAR] Milo, seed 42, ref milo.png | [SCENE] ... | [MOTION] slow, smooth, no morph | [SOUND] ...' TOOLCHAIN: Midjourney v6 stills > Topaz 2x upscale > Runway Gen-4 motion (seed 42, camera lock) > ElevenLabs (Milo voice, one voice ID) > CapCut (200ms dissolve, -14 LUFS, 'warm rain' LUT). WORKFLOW: 1) sheet+ref 2) stills per scene 3) upscale 4) animate 5) voice+SFX 6) grade. SCENES: S1 rainy street, lantern unlit, rain SFX + soft piano. S2 lantern glows gold, rain turns to sparkles, chime rises. S3 Milo shares umbrella with friends, shared glow, warm meow. CHECK: freeze frame S1 vs S3 — same eyes/scarf/seed or redo. CARRY: ref image + seed + voice ID into every scene.
```

966 characters. Why this shape wins an animation director's trust: the
character lock is pinned three ways at once (fixed design description,
fixed seed 42, the same reference image in every prompt) with a
freeze-frame check that forces a redo when the cat drifts; the prompt
template splits style, character, scene, motion and sound into slots
that stay identical except the scene; the tool chain names versions and
numbers (Midjourney v6, Topaz 2x, Runway seed 42 with camera lock, one
ElevenLabs voice ID, 200ms dissolves, -14 LUFS, the warm-rain LUT) so a
studio can rerun it exactly; and the three scenes show the whole arc —
unlit lantern in the rain, the gold glow turning rain to sparkles, the
shared umbrella — with the same locks carried into every scene.

## Running it

```sh
python3 main.py
```

The script reads the formula from `entry.txt`, checks it first — 1–1000
characters, not only white space, no leading or trailing blank space,
all five parts present (character lock, prompt template, tool chain,
workflow, scenes) — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) and prints it. After writing, it reads the
file back to confirm the emitted text matches the recorded formula
exactly.

## Bounty

- Competition: https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
- Prize: $2 across 3 places ($1 / $0.60 / $0.40)
- Entry: `entry.txt`
