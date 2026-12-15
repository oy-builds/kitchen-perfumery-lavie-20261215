"""Write the kitchen perfumery recipe entry to /output/entry.txt."""

import os

ENTRY = """Kitchen Perfumery: Inspired by La Vie Est Belle (50 g)
An original inspired-by blend from the public notes only.
Use a 0.1 g scale. Weigh into a clean glass jar:
Top: blackcurrant oil 1.0 g, pear oil 1.0 g.
Heart: iris oil 1.0 g, jasmine oil 1.5 g, orange blossom oil 0.5 g.
Base: praline oil 1.0 g, vanilla oil 1.5 g, patchouli oil 0.5 g, tonka bean oil 1.0 g.
Plus perfumer's alcohol 41.0 g. Total 50.0 g (18% fragrance oils).
1) Add the alcohol, then base, heart and top oils in that order.
2) Cap and swirl 30 seconds until clear; label with the date.
3) Macerate in a cool, dark cupboard for 14 days, swirling gently once daily.
4) Pour into a spray bottle, rest 48 hours, then wear.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not use it if it irritates.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
