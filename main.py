#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — writes the entry to /output/entry.txt.

The horoscope: Saturn enters the standup, and the forecast is a small,
painfully true lie every developer has told — "no blockers" — with the
universe politely pretending to believe it. Horoscope voice up front,
the sting at the end, no stock zodiac lines and no stock bug jokes.
"""

import os

HOROSCOPE = "Saturn enters your standup: you will say 'no blockers' while blocked on three things, and the universe will respect the lie."


def main() -> None:
    """Write the one-line horoscope to /output/entry.txt, nothing else."""
    if not 1 <= len(HOROSCOPE) <= 159 or not HOROSCOPE.strip():
        raise ValueError("horoscope must be a non-empty line of 1 to 159 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(HOROSCOPE)
    # Read it back: the gate counts 1-159 characters, so confirm the file
    # on disk is exactly the line we meant to send, no newline added.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != HOROSCOPE:
        raise ValueError("entry.txt does not match the horoscope")


if __name__ == "__main__":
    main()
