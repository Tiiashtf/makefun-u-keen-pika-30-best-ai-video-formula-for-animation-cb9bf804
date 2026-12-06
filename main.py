#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one repeatable animation-video formula to /output/entry.txt.
The formula locks one character, one sound and one look across every scene,
and applies itself scene by scene to "Milo the Orange Cat and the Rain
Lantern". Deterministic, stdlib only, no network, no secrets.
"""

import os
import sys

FORMULA = (
    "LOCKED-CHARACTER AI ANIMATION FORMULA (9:16, 24fps, Pixar-style 3D)\n"
    "CHARACTER SHEET (verbatim every scene): Milo, small orange tabby, big "
    "green eyes, blue knitted scarf. Seed 4177 fixed. Ref milo_ref.png (3/4) "
    "as first frame + --cref every scene.\n"
    "PROMPT TEMPLATE: '[SHEET], [action], [setting], Pixar-style 3D, soft warm "
    "light, 9:16, 24fps, smooth motion, seed 4177, --ar 9:16'.\n"
    "WORKFLOW: 1) Lock sheet+seed+ref. 2) Gen 3 scenes, same settings. "
    "3) Voice: one ElevenLabs voice 'Warm Milo' (stability 0.45) for every meow. "
    "4) Sound: rain -18dB, piano 72bpm, meow on beats. "
    "5) Upscale 1080x1920, denoise 0.3.\n"
    "TOOLS: Pika 2.2 (video) + ElevenLabs (voice) + CapCut (edit/mix).\n"
    "S1: Milo walks alone, gentle rain, lantern unlit, grey-blue light.\n"
    "S2: Lantern glows warm gold, rain turns to sparkles, light on Milo's fur.\n"
    "S3: Milo shares the light with friends under one big umbrella.\n"
    "CARRY-OVER: same sheet, seed, ref, voice, palette (orange/gold/blue) "
    "and 24fps every scene; re-check ref match each scene."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never delete the output directory itself: only clear its contents.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.unlink(path)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # Verify what was written, byte for byte.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != FORMULA:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    chars = len(written)
    if not (1 <= chars <= 1000) or not written.strip():
        print(f"entry.txt invalid: {chars} chars", file=sys.stderr)
        return 1
    print(f"wrote {path}: {chars} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
