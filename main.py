"""Scene-Locked: The Milo Animation Formula.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import hashlib
import os

ENTRY = """MILO SCENE-LOCK: Milo the Orange Cat and the Rain Lantern.
LOCK (verbatim every shot): "Milo, small orange tabby, amber eyes, cream belly, faded red scarf, round face, 3/4 view, eye level; seed 42; 16:9, 24fps."
LOOK: teal-blue rainy night, warm amber lantern glow, amber rim light on Milo, soft film grain, shallow depth of field.
SOUND: rain bed -18dB, lantern hum 220Hz sine -24dB, gentle piano 60bpm, no dialogue, one chime per cut.
TEMPLATE: [LOCK] + [SCENE] + [CAMERA] + [LIGHT] + [SOUND]. Negative: no extra cats, no text, no drift.
SCENES: 1 Rainy street, Milo under awning, wide, lantern dark. 2 Alley, lantern found, close-up, first glow. 3 Lantern lit, amber halo, tracking. 4 Rain eases, Milo carries lantern home, crane. 5 Dawn, lantern fades, sunrise, static.
WORKFLOW: storyboard 5 shots, image ref seed 42, Runway Gen-4 image-to-video 5s motion 5, Kling 1.6 upscale, DaVinci grade teal shadows/amber highlights, mix -14 LUFS, QC: check scarf, eyes, seed each cut; reject any drift."""

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %s (%d chars, sha256 %s)"
          % (path, len(text), hashlib.sha256(text.encode("utf-8")).hexdigest()))


if __name__ == "__main__":
    main()
