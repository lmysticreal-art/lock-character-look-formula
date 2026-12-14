#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one reusable AI video formula.

Prints the formula and writes it to $OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, no inputs.
"""

import os
from pathlib import Path

FORMULA = """1 SHEET:front/3/4/profile/full-body,6 expressions,hands,prop. ANCHOR verbatim every prompt:'Milo,9,round face,copper bowl-cut,green eyes,left freckle,teal hoodie,mustard shorts,red sneakers,4-head body,brass key;#0F766E/#F59E0B.'
2 SHOT:[ANCHOR]+[action]+[lens/move]+[light]+[flat 2D,outline]. Negative:hair/outfit/age change,extra fingers,duplicate,text.
3 LOCK:same seed+ref(or LoRA,fixed weight)EVERY shot;keyframes first,animate between;next shot=last approved frame;wardrobe/prop/set/palette only if scripted;cut on action,match eyeline.
4 VOICE:1 locked profile(age/pitch/pace/accent)+TTS;dialogue first,max12 words/shot,cuts/lip-sync to track,never re-voice.Ambience bed,music -18dB under speech,SFX on beats.
5 QC:approve first/mid/last vs sheet;reject drift/hands/flicker.Upscale/interpolate LAST;1080x1920,24/30fps H.264,-14LUFS;check muted+audio-only.
6 FIX:drift->tighter crop/stronger ref;swap->negative+ref;lip->re-time;flicker->less motion.2 fails->simplify shot,never edit ANCHOR."""


def main() -> None:
    assert 1 <= len(FORMULA) + 1 <= 1000, len(FORMULA) + 1
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")
    print(FORMULA)


if __name__ == "__main__":
    main()
