#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line -- the funniest one-line hotel review a cat would leave
for its human -- to /output/entry.txt.

Stdlib only, fully deterministic: the same line every run.
"""

import os

REVIEW = (
    "Food: five stars. Bed: four — it snores and steals the covers. "
    "Service: one star — the staff vacuums during my nap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
