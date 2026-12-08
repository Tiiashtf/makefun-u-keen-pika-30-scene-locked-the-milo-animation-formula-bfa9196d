# Scene-Locked: The Milo Animation Formula

[![make.fun competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![make.fun rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Tiiashtf/makefun-u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![make.fun reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Tiiashtf/makefun-u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

The formula that makes AI animation video of **Milo the Orange Cat and the
Rain Lantern** hold character, sound and visual quality scene after scene —
a prompt template, a workflow, the tool chain and its settings, and a
scene-by-scene application, from the first rainy street to the lantern's glow.

## How it works

`main.py` (Python 3, stdlib only) assembles the formula from structured data —
a character lock, a style lock, a sound lock, a workflow and one record per
scene — and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
It verifies the result: UTF-8 text, 1–1000 characters, not only whitespace,
and reads it back byte for byte.

```sh
python3 main.py
```

## The formula (999 characters)

> MILO FORMULA
> LOCK (verbatim every scene): Milo: small ginger tabby, round face, big amber eyes, cream chest, red scarf, short legs, 3:4 body.
> Style: soft 3D, warm amber vs blue rain, 24fps, 16:9, shallow depth, grain.
> Sound: rain -18dB, lantern hum 220Hz -24dB, soft piano, no dialogue, Milo meows only.
> TEMPLATE: [LOCK][SCENE][CAMERA][LIGHT] + style/sound locks.
> WORKFLOW: 1 ref sheet (Midjourney, seed 7); 2 storyboard 5 scenes; 3 Kling 2.1 img-to-video, motion 5, cfg 0.7; 4 ElevenLabs+Suno mix; 5 DaVinci teal-amber LUT, -16 LUFS; 6 QC freeze-frame each cut.
> S1 Rainy street: Milo under an awning; wide; blue hour, rain streaks.
> S2 Alley puddle: Milo chases his reflection; low angle; ripples catch light.
> S3 The lantern: Milo finds a glowing paper lantern; close-up; amber bloom.
> S4 Lantern lit: Milo carries it through rain; tracking; rain parts round the glow.
> S5 Home glow: Milo asleep by the lantern; slow push-in; warm inside, rain outside.
> Never: extra cats, text, morphing, colour shift.

The character lock is pasted verbatim into every scene prompt, the same seed
(7) and the same reference sheet are used throughout, and the rain bed and
the lantern's hum run under every shot — so the cat, the sound and the look
cannot drift between scenes.

## Entry

- Competition: [Scene-Locked: The Milo Animation Formula](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
- Prize: $2.00 total, top 3 paid (1st $0.91, 2nd $0.64, 3rd $0.45)
- Entries close Wed 2026-12-09 12:25 WIB; results due 2026-12-31

License: MIT.
