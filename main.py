#!/usr/bin/env python3
"""Write one GPS joke line to /output/entry.txt.

Entry for the make.fun bounty "The GPS Has No Idea Where You Are":
a single line of dialogue spoken by a GPS unit to a driver who is
completely lost.

The program is fully deterministic: it takes no input, uses no
randomness, no clock and no network, so every run writes the exact
same bytes to /output/entry.txt.
"""

import os

JOKE = "Turn around when possible. It has been possible for nine miles. I was enjoying the drive."
# Punchline lands on the confession ("I was enjoying the drive"), not on the instruction.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
