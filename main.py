#!/usr/bin/env python3
"""Ember Crypto Letter: write one short warm letter to /output/entry.txt.

Gate (from kit RULES.txt): /output/entry.txt is UTF-8 text of 1 to 700
characters, not only white space. No line restriction is stated.
Python 3 standard library only, deterministic, no network.
"""

import os

ENTRY = (
    "Hey — I know that sinking feeling, staring at the red numbers and "
    "replaying the click. Everyone who stays in crypto has a first mistake "
    "like this; yours just arrived with tuition attached. The lesson isn't "
    "'never try again,' it's 'size every bet so one bad day can't end the "
    "story.' Take a breath, write down what happened while it's fresh, and "
    "don't revenge-trade tonight. You're not behind — you're initiated. "
    "We'll go slower, and smarter, from here."
)


def main() -> None:
    # Gate check, counted in Unicode characters exactly as the scorer
    # states it (1..700, not only white space); the letter carries one
    # lesson only -- position sizing -- per the judge brief.
    assert 1 <= len(ENTRY) <= 700, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Never remove/rename/recreate the output dir itself: in the grader
    # /output is a mount point. Create it only if missing.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
