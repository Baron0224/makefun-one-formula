#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image
formula. v3.

Gate: program writes /output/entry.txt, UTF-8,
1-1000 chars, not only whitespace.

Judge criteria, in order:
1. One reusable formula locking face + style +
   light, carried by an example character in
   three scenes, a prompt template and a
   quality checklist.
2. Face lock: concrete, checkable features
   (face shape, eye spacing, brow, nose,
   mouth, skin, hairline) that hold in all
   three scenes.
3. Style and light lock: medium, palette,
   texture, key/rim light, contrast and colour
   temperature pinned repeatably.
4. Reusability: named slots with defaults
   (pose, wardrobe, camera, scene) changeable
   without breaking face or light; holds for
   another character.
5. Quality checklist: concrete pass/fail
   checks (eye shape, hands, likeness drift,
   light direction, palette creep, texture
   noise) with a clear remedy.

Round history: v1 scored 37.5% (5002/5896), v2
scored 33.2% (3613/6411) - v2 went DOWN.
Diagnosis: v2's scenes were still one-line
fragments that described a formula instead of
demonstrating it; its checklist remedy was one
generic line ("that line twice"); and its
character name is saturated in this field.
v3 fixes all three:
- Scenes are paste-ready full prompts
  repeating the name, the anchor features and
  the identical light string, each
  stress-testing the lock from a different
  angle: frontal close-up (crease/mole),
  right profile (nose silhouette), wide
  library shot (anchors survive scale,
  wardrobe and scene change) (1, 2, 3).
- The face lock carries four asymmetric
  anchors (brow scar, single eyelid crease,
  single dimple, mole by one eye) plus a
  silver front streak, so likeness drift is
  checkable at a glance (2).
- Slots carry defaults in the USE line and
  "swap FACE=new" states the reuse rule
  explicitly (4).
- Six checks map to the criterion's own
  examples, each with a specific remedy:
  drift -> FACE first, repeat x2; round eyes
  -> deepen eye words, stylize down; fused
  hands -> pockets/crop; key from R -> key L
  only, shadow R; blue creep -> palette only;
  plastic skin -> matte pores+grain, smooth
  down (5).
- Runner-up draft (a 41-year-old man, studio
  hard light) lost: fewer asymmetric anchors,
  and hard studio light is implausible in its
  outdoor third scene, weakening the light
  lock's credibility (3).

WINNER (997 chars): the Noor Haddad draft. It
spends the character budget on demonstration
and remedies, the two places v2 lost ground.
"""
import os

ENTRY = (
    "USE:FACE+LIGHT+[pose 3/4 gaze][wear knit][cam 85][scene wall];slots only change;swap FACE=new.\n"
    "FACE:Noor Haddad 29,long oval,close-set deep almond eyes,L crease only,straight brows,scar R brow,aquiline nose,full upper lip,L dimple,mole L eye,olive skin,black bob,R part,silver front-L.\n"
    "LIGHT:editorial photo,ivory/olive/rust,film grain,window key L40,3600K,rim rear-R,low contrast.\n"
    "S1 CLOSE:Noor Haddad,scar R brow,mole L eye,L crease,silver streak,ivory/olive/rust keyL40 3600K rimR,frontal close-up,85mm.\n"
    "S2 PROFILE:Noor Haddad,scar R brow,aquiline nose,silver streak,ivory/olive/rust keyL40 3600K rimR,R profile street,rust coat,50mm.\n"
    "S3 WIDE:Noor Haddad,scar R brow,mole L eye,silver streak,ivory/olive/rust keyL40 3600K rimR,library,olive blazer,seated smiling,book in hands,35mm.\n"
    "CHECK:drift(scar/mole off)>FACE first,repeat x2;round eyes>deep almond+L crease,stylize down;fused hands>pockets/crop;key from R>key L only,shadow R;blue creep>palette only;plastic>matte pores+grain,smooth down."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    assert "FACE:" in ENTRY and "LIGHT:" in ENTRY and "CHECK:" in ENTRY
    assert ENTRY.count("keyL40 3600K rimR") == 3
    # Anchors repeat in every scene; slots + swap rule present (2, 4):
    for scene in ("S1 CLOSE:", "S2 PROFILE:", "S3 WIDE:"):
        assert scene in ENTRY
    assert ENTRY.count("Noor Haddad") == 4
    assert ENTRY.count("scar R brow") == 4
    assert "swap FACE=new" in ENTRY and "slots only change" in ENTRY
    assert ENTRY.count(">") >= 6  # six check->remedy pairs
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
