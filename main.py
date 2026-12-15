"""Kitchen Perfumery entry: writes the recipe text to /output/entry.txt."""

import os

ENTRY = """La Vie Est Belle-inspired perfume oil, 30g (original blend, not the original)
Fragrance oils - Top: pear 0.6g, blackcurrant 0.3g. Heart: iris 0.9g, jasmine 0.9g, orange blossom 0.6g. Base: praline 0.9g, vanilla 0.9g, patchouli 0.3g, tonka bean 0.6g. Jojoba oil 24.0g (6.0g oils + 24.0g jojoba = 30g).
1) Put the jojoba in a clean 50ml glass roller bottle on a 0.1g scale, tare, then add the base oils, heart oils and top oils, taring between each. 2) Cap and roll between your palms for 1 minute. 3) Macerate in a dark cupboard for 7 days, rolling daily; if it still smells harsh, rest it 7 more days.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not use it if it irritates."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
