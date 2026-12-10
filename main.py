#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to /output/entry.txt and prints it
byte-identical to stdout. Standard library only.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night I sold everything at 3 a.m., after hours watching "
    "the chart sink? I locked in the loss just to stop the fear \u2014 then "
    "watched it climb back for weeks without me.\n"
    "\n"
    "That night taught me the dip was never the real cost. "
    "Deciding while panicked was.\n"
    "\n"
    "So now: nothing after midnight, and never sell a decision fear wrote. "
    "Write down why you buy, and let future me check it first.\n"
    "\n"
    "Hold on. You survived the worst night. "
    "You can survive the next one too.\n"
    "\n"
    "\u2014 me\n"
)

assert 1 <= len(LETTER) <= 500, f"letter is {len(LETTER)} chars, must be 1-500"
assert LETTER.strip(), "letter must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER, end="")


if __name__ == "__main__":
    main()
