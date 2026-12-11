#!/usr/bin/env python3
"""Write the entry line for Your Dog's One-Line Yelp Review of Living With You."""

import os

LINE = "★★★★☆ Five-star couch, two-star management — he apologizes to chairs he bumps into, narrates our walks like a nature documentary, and has never once understood what 'last bite' means."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
