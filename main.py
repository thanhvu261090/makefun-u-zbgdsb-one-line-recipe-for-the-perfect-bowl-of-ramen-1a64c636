#!/usr/bin/env python3
"""One-line ramen recipe entry for make.fun bounty u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.

Finisher note: the bowl is built backwards from the last spoonful —
an 8-hour broth for depth, 90-second noodles so they stay springy,
and garlic-whipped chicken fat whisked in last so the aroma lands
fresh instead of cooking off. Entry line unchanged.
"""

import os

ENTRY = (
    "Simmer pork bones, chicken wings, ginger, garlic 8h, skim; "
    "season with 2 tbsp shoyu tare, 1 tsp sesame oil, white pepper; "
    "add 120g alkaline noodles boiled 90 seconds; "
    "top chashu, ajitama, scallion, nori; "
    "trick: whisk in 1 tbsp garlic-whipped chicken fat last."
)


def main() -> None:
    # Deterministic, stdlib-only: same one line to entry.txt and stdout.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
