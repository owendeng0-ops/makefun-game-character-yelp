#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play — entry.

Writes the single review line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

LINE = (
    "One star: he skips my cutscenes, hoards 400 potions for a boss he "
    "never fights, then respawns me into the same trap and calls it "
    "my build."
)


def main():
    # Keep the output readable by the grader user, whatever the umask
    # of the sandbox process that launches this entry.
    os.umask(0o022)
    assert 1 <= len(LINE) <= 199 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
