#!/usr/bin/env python3
"""Best AI Video Formula for Animation - writes the formula to /output/entry.txt.

Stdlib only. Deterministic: the same text on every run.
"""

import os

FORMULA = """MILO FORMULA - LOCK CHARACTER, SOUND & QUALITY
CHARACTER SHEET (paste verbatim into every prompt): Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D. Seed 424242 + ref image milo.png every scene, never re-roll.
PROMPT TEMPLATE: '[STYLE] [CHARACTER SHEET], [ACTION], [SETTING], soft warm light, 9:16, 24fps' - change only ACTION, SETTING.
WORKFLOW + TOOLS: stills Flux/Midjourney (seed locked) -> motion Kling 2.1, 5s/clip, motion 5, slow push-in -> Topaz upscale -> CapCut edit.
SOUND: Milo's voice = one ElevenLabs clone (warm, young) for every meow/line; SFX soft rain loop; music gentle piano 70bpm, same track all scenes.
SCENES - Milo and the Rain Lantern: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern glows warm gold, rain turns to sparkles. 3) Milo shares the light with friends under one big umbrella.
BETWEEN SCENES: carry last frame as next scene's first frame; keep seed, sheet, voice, palette; re-check character + light before moving on."""


def main():
    # The grader reads outputs as another user: files must be world-readable.
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    print("Wrote %d characters to %s" % (len(FORMULA), path))


if __name__ == "__main__":
    main()
