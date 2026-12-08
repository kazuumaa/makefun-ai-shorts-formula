"""AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
enforcing the competition gate: 1-280 UTF-8 characters, non-whitespace.
"""

import os

FORMULA = (
    "HOOK 0-2s: alarm, 'My AI farmed overnight \u2014 then it broke.' "
    "Loop: what broke? "
    "CAPS: word-by-word bold white, yellow $, lower-third. "
    "BEATS: 0-6 balance jump; 6-18 agent 02:00/03:30/05:00; "
    "18-24 failure; 24-30 payoff: 'Did it recover?' "
    "TOOLS: CapCut, ElevenLabs, 9:16/30fps."
)

MAX_CHARS = 280


def main() -> None:
    text = FORMULA
    if not text.strip():
        raise SystemExit("formula is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"formula is {len(text)} chars, over the {MAX_CHARS} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
