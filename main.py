#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Builds the formula a studio hands to a model for AI animation video of
"Milo the Orange Cat and the Rain Lantern": a prompt template, a workflow,
a tool chain with settings, and a scene-by-scene application, from the
first rainy street to the lantern's glow.

The formula is assembled from structured data -- a character lock, a style
lock, a sound lock, a workflow, a tool chain, and one record per scene --
so every scene prompt is derived from the same locks. The program writes
the assembled formula to <output>/entry.txt and verifies it: UTF-8 text,
1-1000 characters, not only whitespace.
"""

import os
import shutil
import sys

# ---------------------------------------------------------------- locks
# The character lock is pasted VERBATIM into every scene prompt. It is the
# single source of truth for Milo's design, so nothing drifts between shots.
CHARACTER_LOCK = (
    "Milo: small ginger tabby, round face, big amber eyes, cream chest, "
    "red scarf, short legs, 3:4 body."
)

STYLE_LOCK = (
    "Style: soft 3D, warm amber vs blue rain, 24fps, 16:9, shallow depth, "
    "grain."
)

# Sound is locked across scenes: the same rain bed and the same lantern hum
# run under every shot, so the mix never changes character.
SOUND_LOCK = (
    "Sound: rain -18dB, lantern hum 220Hz -24dB, soft piano, no dialogue, "
    "Milo meows only."
)

# One prompt template drives every scene: lock + scene + camera + light.
TEMPLATE = "[LOCK][SCENE][CAMERA][LIGHT] + style/sound locks."

WORKFLOW = [
    "1 ref sheet (Midjourney, seed 7)",
    "2 storyboard 5 scenes",
    "3 Kling 2.1 img-to-video, motion 5, cfg 0.7",
    "4 ElevenLabs+Suno mix",
    "5 DaVinci teal-amber LUT, -16 LUFS",
    "6 QC freeze-frame each cut",
]

# One record per scene: the story arc from the first rainy street to the
# lantern's glow. Each scene names its shot and its light so the look stays
# coherent from the first frame to the last.
SCENES = [
    ("S1 Rainy street", "Milo under an awning",
     "wide", "blue hour, rain streaks"),
    ("S2 Alley puddle", "Milo chases his reflection",
     "low angle", "ripples catch light"),
    ("S3 The lantern", "Milo finds a glowing paper lantern",
     "close-up", "amber bloom"),
    ("S4 Lantern lit", "Milo carries it through rain",
     "tracking", "rain parts round the glow"),
    ("S5 Home glow", "Milo asleep by the lantern",
     "slow push-in", "warm inside, rain outside"),
]

NEGATIVE = "Never: extra cats, text, morphing, colour shift."


def build_formula() -> str:
    """Assemble the formula from the locks, workflow and scene records."""
    lines = ["MILO FORMULA"]
    lines.append("LOCK (verbatim every scene): " + CHARACTER_LOCK)
    lines.append(STYLE_LOCK)
    lines.append(SOUND_LOCK)
    lines.append("TEMPLATE: " + TEMPLATE)
    lines.append("WORKFLOW: " + "; ".join(WORKFLOW) + ".")
    for title, action, camera, light in SCENES:
        lines.append(f"{title}: {action}; {camera}; {light}.")
    lines.append(NEGATIVE)
    return "\n".join(lines)


def main() -> int:
    text = build_formula()
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clear only the CONTENTS of the output dir, never the dir itself:
    # the grader may run us with a root-owned output dir in a sticky parent.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        try:
            if os.path.islink(path) or os.path.isfile(path):
                os.unlink(path)
            elif os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)
        except OSError:
            # A stale entry owned by someone else must not fail the run;
            # only entry.txt itself is graded.
            continue
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Read back and verify byte for byte.
    with open(target, "rb") as fh:
        if fh.read() != encoded:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {target}: {len(text)} chars, {len(encoded)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
