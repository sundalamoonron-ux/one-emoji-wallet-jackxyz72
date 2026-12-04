#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

The wallet today is a black hole: money goes in, and it never comes
back out. Not empty in a boring way — actively devouring. Every trader
knows the feeling: you check the balance, it is somehow lower than
yesterday, and there is nothing to show for it. That is the whole joke,
and the whole truth, in a single glyph.

Writes exactly one emoji (U+1F573 BLACK HOLE) and nothing else to
/output/entry.txt — no trailing newline, no extra characters.
"""

import os

EMOJI = "\U0001F573"  # 🕳 BLACK HOLE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
