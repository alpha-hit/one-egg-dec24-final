"""Write the one-line entry for the make.fun egg-breakfast bounty (final).

Round 1's white-miso soft scramble placed 3204/4248 and the round-2 capers
polish never reached the board, so the final changes angle completely:
instead of flavouring the egg from inside or basting it in briny oil, the
upgrade is a sweet-salty caramel lacquered onto its crisping edges.
Three original candidates were drafted; only the sharpest is written:

1. CHOSEN -- "Fry one egg in hot oil, drizzle 1 tsp fish sauce + 1/2 tsp
   sugar around the edges to caramelize 20 seconds: lacy amber frills,
   jammy yolk, sweet-salty crunch in every bite." One small addition does
   three jobs at once (seasoning, caramel, crunch), with exact amounts and
   timing, a genuinely surprising sweet-salty twist, and a texture contrast
   a judge can picture instantly. It avoids every crowded lane in this
   field: no miso, no capers, no cheese crisp, no 'nduja, no truffle, no
   chili crisp.
2. Rejected -- "Mash 1 anchovy fillet into 1 tbsp butter, melt until
   foaming, fry one egg in it 90 seconds, finish with lemon zest: crisp
   edges, molten yolk, deep savory brightness." Punchy and specific, but
   anchovy splits judges before they taste it, and flavoured-butter eggs
   are a familiar trick.
3. Rejected -- "Toast 1 tsp dukkah in olive oil 20 seconds, crack in one
   egg and cover 60 seconds: set white, runny yolk, warm hazelnut-sesame
   crunch in every bite." Nice crunch, but dukkah is unfamiliar to many
   judges and a spice sprinkle reads as garnish, not a serious upgrade.
"""

import os

ENTRY = (
    "Fry one egg in hot oil, drizzle 1 tsp fish sauce + 1/2 tsp sugar "
    "around the edges to caramelize 20 seconds: lacy amber frills, "
    "jammy yolk, sweet-salty crunch in every bite."
)


def main() -> None:
    assert 1 <= len(ENTRY) < 180, len(ENTRY)
    assert "http" not in ENTRY and "#" not in ENTRY
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
