"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line (1-199 characters) to /output/entry.txt.
The line sells a life jacket to a fish: the most useless safety gear
for the one creature that can never drown, pitched dead straight.
"""

import os

ENTRY = (
    "Life jacket, $24.99 \u2014 Coast Guard approved, one size fits all, "
    "because even the best swimmer deserves a day off."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
