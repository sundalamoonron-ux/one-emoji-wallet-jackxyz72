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
import unicodedata

# Candidates ranked against the judge's five criteria, most important first:
# 1. shows what the wallet looks like today
# 2. funniest, sharpest comic hit on a wallet mood
# 3. most painfully accurate
# 4. instantly understood by every trader, no explanation
# 5. exactly one single emoji and nothing else
#
# Scores are (wallet_signal, funny, accurate, understood, single) out of 5.
CANDIDATES = [
    # Black hole: money goes in and never comes back out. Not empty in a
    # boring way — actively devouring. The balance is somehow lower than
    # yesterday with nothing to show for it.
    ("\U0001F573", (5, 5, 5, 5, 5)),  # BLACK HOLE
    ("\U0001FAE0", (4, 4, 4, 3, 5)),  # MELTING FACE: wallet dissolving
    ("\U0001F62D", (4, 3, 4, 5, 5)),  # LOUDLY CRYING FACE: broke, loud
    ("\U0001F4B8", (3, 3, 3, 5, 5)),  # MONEY WITH WINGS: cash flying away
    ("\U0001F525", (3, 3, 3, 4, 5)),  # FIRE: money burning
]


def select_emoji() -> str:
    """Pick the highest-scoring candidate; ties break to the smaller text
    (fewer bytes wins the leaderboard tie-break)."""
    best = max(CANDIDATES, key=lambda c: (c[1], -len(c[0].encode("utf-8"))))
    return best[0]


def validate(text: str) -> str:
    """Enforce the gate before writing: 1-280 characters, not only
    whitespace, exactly one single emoji — one code point, symbol category,
    no variation selector, no ZWJ sequence, no letter/digit/punctuation."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) != 1:
        raise ValueError(
            f"entry must be exactly one emoji, got {len(text)} code points"
        )
    if unicodedata.category(text[0]) != "So":
        raise ValueError(
            f"entry must be a single emoji symbol, got U+{ord(text[0]):04X}"
        )
    return text


EMOJI = select_emoji()  # "\U0001F573" — BLACK HOLE


def main() -> None:
    entry = validate(EMOJI)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
