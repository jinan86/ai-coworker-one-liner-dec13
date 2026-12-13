#!/usr/bin/env python3
"""Write one funny line about working with an AI coworker."""

import os

LINE = (
    "My AI coworker never steals my lunch — it finishes my sentences "
    "and returns them as deadlines with my name on them."
)


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line must not be whitespace-only")
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry line length {len(LINE)} outside 1-120 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
