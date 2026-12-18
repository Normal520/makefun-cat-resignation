#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes one single line (at most 25 words, at most 200 characters)
to /output/entry.txt, falling back to ./output/entry.txt locally.
"""

import os

LINE = (
    "Effective immediately, I resign: after six years of 6 a.m. "
    "performance reviews, you still serve dinner late and applaud "
    "the dog for merely sitting."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
