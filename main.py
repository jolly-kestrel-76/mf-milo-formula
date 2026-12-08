#!/usr/bin/env python3
"""Write the Milo Animation Formula entry to /output/entry.txt.

Scene-locked formula for AI animation video of Milo the Orange Cat
and the Rain Lantern: a reusable scene template with fixed character,
sound and look blocks, three named scenes, and a concrete workflow
with exact settings. Stdlib only.
"""

import os

ENTRY = (
    "TEMPLATE: [CAT]+[BEAT]+[CAMERA]+[LOOK]+[SOUND]; paste blocks verbatim, change only BEAT.\n"
    "CAT: Milo, small orange tabby kitten, cream belly, white chest patch, green eyes, pink nose, round ears, dark-tipped tail; same design in every shot; reuse S1 frame as reference.\n"
    "SOUND: rain -18dB, lantern hum 220Hz -24dB, piano A minor -30dB, all steady; no voiceover, whisper narration in S3 only.\n"
    "LOOK: teal rainy night, amber lantern light, rim light on wet fur, 16:9, shallow depth, grain.\n"
    "S1 RAINY STREET: Milo shelters under an awning as rain streaks past; slow push-in at eye level.\n"
    "S2 FIRST LANTERN LIGHT: Milo paws a paper lantern; it lights, amber glow down the wet street; low orbit.\n"
    "S3 GLOW FINALE: Milo sleeps curled by the lantern as rain eases; slow crane up.\n"
    "WORKFLOW: seed 42 locked; 5s clips, 24fps, 1280x720, Runway Gen-4 or Pika 2.2; negative: extra limbs, morphing face, changing fur, text, watermark; check clips vs CAT frame by frame; mix to SOUND levels, master -14 LUFS."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be blank"
    text.encode("utf-8")  # gate requires valid UTF-8 text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"---\nchars: {len(text)}")


if __name__ == "__main__":
    main()
