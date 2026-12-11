#!/usr/bin/env python3
"""A dog leaves a Yelp review for the human it lives with.

The joke: the dog rates the household like a restaurant guest —
praising the food and the belly-rub service while complaining,
in the most wounded tone possible, about the one unforgivable
policy: no second dinner, no matter how starving the performance.
"""

import os

# Construction notes:
# - Open with a star rating, because Yelp reviews live and die by stars.
# - Praise first (chef, service), so the complaint lands harder.
# - The grievance has to be tiny to a human and enormous to a dog.
LINE = (
    "★★★★☆ Chef is generous, belly-rub service is prompt, walks "
    "happen daily — but management flatly refuses a second dinner, "
    "even after my Oscar-worthy starvation act beside the empty bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
