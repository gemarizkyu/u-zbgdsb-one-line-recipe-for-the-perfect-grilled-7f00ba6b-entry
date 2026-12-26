"""Parmesan-crust shokupan grilled cheese, as one cookable line.

The program writes a single sentence to /output/entry.txt: the bread,
the cheese blend and amounts, the fat on the crust, the low covered
heat, and the upright rest that keeps the crust crisp.
"""

import os

PARTS = [
    "Butter 2 thick shokupan slices outside, dust with 5g Parmesan;",
    "fill edge-to-edge 50g grated fontina, 30g sharp cheddar, 1t Dijon;",
    "cook covered at 150°C, 3 min/side till deep-gold, rest upright 60s.",
]

LINE = " ".join(PARTS)


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
