#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — make.fun bounty entry.

Writes one short letter to /output/entry.txt (and prints it byte-identical
to stdout). Python stdlib only, deterministic.
"""

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold your first coins at 2 a.m. because the "
    "chart was red and your hands were shaking? You woke to green candles "
    "and a smaller wallet — but the real loss was sleep, and trust in "
    "yourself.\n"
    "\n"
    "The lesson: fear sells cheaper than any dip. So decide before the "
    "panic, write the plan down, and let the plan hold the coins when your "
    "hands can't.\n"
    "\n"
    "Reading this years from now, I hope you still check the plan "
    "first — and sleep second.\n"
    "\n"
    "Love,\n"
    "you — the one who learned"
)

assert 1 <= len(LETTER) <= 500, f"letter length {len(LETTER)} out of range"

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER, end="")
