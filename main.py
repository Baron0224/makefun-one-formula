#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image formula. v2.

Gate: program writes /output/entry.txt, UTF-8, 1-1000 chars,
not only whitespace.

Round 1 ranked v1 5002 of 5896 (win rate 374521). v1 was
five compressed blocks mirroring the criteria; it read like
shorthand notes about a formula rather than a formula a
stranger could paste and run. The scenes were fragments
("Mara at a cafe table, morning"), so criterion 1's "example
character in three scenes" was asserted, not shown. v2
rewrites every block as working text.

Judge criteria, in order:
1. One reusable formula locking face + style + light,
   carried by an example character in three scenes, a
   prompt template and a quality checklist.
2. Face lock: concrete, checkable features (face shape,
   eye spacing, brow, nose, mouth, skin, hairline) that
   hold in all three scenes.
3. Style and light lock: medium, palette, texture,
   key/rim light, contrast and colour temperature pinned
   in words a second person could repeat exactly.
4. Reusability: named slots with defaults (pose,
   wardrobe, camera, scene) changeable without breaking
   face or light; the formula would hold for another
   character too.
5. Quality checklist: concrete pass/fail checks (eye
   shape, hands, likeness drift, light direction, palette
   creep, texture noise) with a clear remedy.

v2 design: both locks are now quoted strings labelled
"verbatim", so the reader sees the exact paste (2, 3) and
the face lock ends with the consistency tokens models
actually obey ("same woman, identical face"). The formula
line names the five slots in order and states the one rule
that makes it reusable (4). Each scene is a full prompt
fragment with pose and wardrobe already filled, so the
three scenes demonstrate the formula instead of describing
it (1). The checklist keeps yes/no checks but the remedy
is now attached to the check line itself ("that line
twice"), and a NEGATIVE line names the drift directions
to suppress, which is how these formulas are really run
(5). Length was trimmed in five passes to land at 989 of
the 1000 allowed characters, spending the budget on scene
detail rather than labels.
"""
import os

ENTRY = (
    "FACE LOCK (verbatim): \"Mara Voss, 34, heart-shaped face, "
    "wide-set grey-green eyes, straight brows, narrow nose, "
    "small bump, full lower lip, mole left of chin, nose "
    "freckles, centre-parted dark-blonde shoulder hair, same "
    "woman, identical face\"\n"
    "STYLE+LIGHT LOCK (verbatim): \"editorial photo, "
    "cream/sage/terracotta palette, film grain, window key "
    "light camera-left 45deg, warm 3800K, soft rim behind "
    "right, low contrast, lifted shadows, 85mm\"\n"
    "FORMULA: FACE LOCK + STYLE+LIGHT LOCK + SCENE + POSE + "
    "WARDROBE; vary only last three.\n"
    "1 CAFE: Mara at a cafe table, chin level, cream knit, "
    "cup in hands.\n"
    "2 STREET: Mara on a rainy street, umbrella down, rust "
    "coat, looking back.\n"
    "3 LIBRARY: Mara reaching for a high shelf book, sage "
    "cardigan.\n"
    "CHECK (any NO = rerun, that line twice): grey-green "
    "wide-set eyes? mole left of chin? centre-parted hair? "
    "key light camera-left? palette only "
    "cream/sage/terracotta? five fingers?\n"
    "NEGATIVE: different woman, rounder jaw, dark eyes, "
    "beauty filter, flash, neon."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-1000 chars).
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
