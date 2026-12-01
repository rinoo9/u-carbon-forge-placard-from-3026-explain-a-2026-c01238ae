#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single sentence — a museum wall card from the year 3026
explaining the 2026 rice cooker to future archaeologists, in a flat
official curatorial voice — to /output/entry.txt.
"""

import os

ENTRY = (
    "Exhibit 7: the rice cooker, a squat electric pot whose single button "
    "was pressed each morning and whose keep-warm light then burned "
    "unnoticed for forty years, a permanently plugged-in appliance beside "
    "the sink that outlasted three stoves and two refrigerators."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
