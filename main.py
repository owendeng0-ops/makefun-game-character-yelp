#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play — entry.

The character narrates: skipped cutscenes, 400 hoarded potions, and
respawns straight back into the same trap, blamed on the build.
Writes the single review line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

STAR_RATING = "One star"
HOARDED_POTIONS = 400
LINE = (
    f"{STAR_RATING}: he skips my cutscenes, hoards {HOARDED_POTIONS} "
    "potions for a boss he never fights, then respawns me into the "
    "same trap and calls it my build."
)


def check_line(line):
    """The review must fit the gate and keep its star rating up front."""
    if not line.strip():
        raise ValueError("review line is empty")
    if len(line) > 199:
        raise ValueError("review line exceeds 199 characters")
    if not line.startswith(STAR_RATING):
        raise ValueError("review must open with its star rating")
    if str(HOARDED_POTIONS) not in line:
        raise ValueError("review lost the hoarded potions")
    if "same trap" not in line:
        raise ValueError("review lost the respawn trap")
    return line


def main():
    # Keep the output readable by the grader user, whatever the umask
    # of the sandbox process that launches this entry.
    os.umask(0o022)
    review = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(review + "\n")


if __name__ == "__main__":
    main()
