"""Lock the Character, Lock the Look: write one reusable AI video formula.

Pure Python 3 standard library, no network. Deterministic output inside
the 1-to-1000-character gate.
"""
import os

FORMULA = (
    "LOCK THE LOOK. 1) Sheet first: original hero (Pip, 8, round face, amber "
    "eyes, teal bob, mustard hoodie, red sneakers, 3-head proportions); "
    "front/side/back, 6 expressions, palette hexes as REF.png; identity never "
    "from text alone. "
    "2) Shot: [REF] + 'same Pip, teal bob, mustard hoodie' + action + camera "
    "(wide/medium/close, lens, move) + light + 'flat 2D storybook lineart'; "
    "negative: 'new face, extra fingers, outfit change, text'. "
    "3) Continuity: fixed seed per scene, image-to-video from last frame, "
    "ref/LoRA 0.7-0.9 if supported; lock wardrobe, props, background; cut on "
    "action, match eyelines. "
    "4) Sound: one cloned voice, fixed pitch/pace; dialogue first, animate "
    "to it, lip-sync; room tone throughout, music -12dB under speech, SFX on "
    "visible causes only. "
    "5) Finish: upscale x2, interpolate 24fps, deflicker, repair hands/faces "
    "per frame; 1080p H.264, -14 LUFS. "
    "6) Fixes: drift - raise ref weight, 3-5s shots, reseed, simpler pose; "
    "voice shifts - re-render from one profile, never TTS defaults."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    assert 1 <= len(FORMULA) <= 1000, "formula outside the 1-1000 gate"
    print("wrote %s (%d characters)" % (path, len(FORMULA)))


if __name__ == "__main__":
    main()
