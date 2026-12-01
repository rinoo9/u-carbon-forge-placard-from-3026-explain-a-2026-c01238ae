#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single sentence — a museum wall card from the year 3026
explaining the 2026 rice cooker to future archaeologists, in a flat
official curatorial voice — to /output/entry.txt.
"""

import os

ENTRY = (
    "Exhibit 7: the rice cooker, a squat electric cauldron that boiled "
    "exactly one grain correctly for forty years while its owners, "
    "fearing hunger more than fire, left it plugged in and steaming day "
    "and night, a permanent household god beside the sink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
