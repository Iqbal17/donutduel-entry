"""Donut Duel entry: one complete donut recipe for 1 kg high-protein flour.

Writes the recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output).
The grader requires entry.txt to be UTF-8 text, 1-1000 chars, not whitespace
only. This program validates the length at runtime and fails loudly instead
of silently truncating mid-sentence.

Decision record (candidate approaches, judged on the three pairwise
criteria: deliciousness, beginner clarity, measurement accuracy):

1. Classic plain donut (lean dough, water, minimal enrichment).
   REJECTED: cheap and simple, but a lean dough dries out fast and tastes
   plain. Loses on "delicious" against enriched recipes, and the crumb is
   less forgiving for a beginner who over-fries by a few seconds.

2. Enriched brioche-style dough (eggs + milk + butter, ~55% hydration).
   CHOSEN: the enrichment gives a soft, rich, bakery-style crumb that reads
   delicious, while exact gram amounts for all 7 core ingredients keep the
   measurements accurate. Every step carries a time and a temperature, so a
   beginner can follow it without guessing.

3. Tangzhong (cooked flour-water roux) method.
   REJECTED: it does keep donuts softer for longer, but it adds a whole
   extra technique, a second set of amounts, and a cooling step. Inside a
   1000-character limit the extra complexity would crowd out the toppings
   and the anti-fail tips, hurting beginner clarity. The brioche dough
   already stays soft when kneaded to full elasticity, so tangzhong's
   marginal gain is not worth the cost.

Baker's percentages (on 1000 g flour): yeast 1.2%, sugar 12%, salt 1.5%,
butter 8%, liquids 55% (450 ml milk + ~100 g eggs).

Revision pass 2: added the yield (24 donuts) so a beginner knows the batch
size, and replaced vague "warm milk" with an exact milk temperature
(35-40 C) so the yeast is neither killed by hot milk nor stalled by cold
milk. Both changes cost 23 characters; total is 986 of 1000.
"""

import os
import sys

RECIPE = """1 kg High-Protein Donut Recipe - makes 24 donuts

Ingredients: 1000 g high-protein flour, 12 g instant yeast, 120 g sugar, 15 g salt, 2 eggs (about 100 g), 450 ml milk (35-40 C), 80 g soft butter, oil for frying.

1. Mix flour, yeast, sugar and salt. Add eggs and milk; knead 10 minutes until smooth.
2. Add butter; knead 8 minutes more until elastic and the dough passes the windowpane test.
3. Cover and proof 60-90 minutes at room temperature until doubled in size.
4. Roll to 1 cm thick, cut 8 cm rings, proof 30 minutes more.
5. Fry in oil at 170-175 C, 60-90 seconds per side, until golden. Drain on paper towels.

Toppings: (1) Classic sugar glaze: 150 g powdered sugar + 3 tbsp milk + a drop of vanilla. (2) Chocolate glaze: 150 g melted dark chocolate + 1 tbsp butter.

Tips: (1) Keep oil at 170-175 C so donuts cook through without soaking up oil. (2) Do not rush proofing; a full rise gives a light, airy crumb. (3) Knead until fully elastic so donuts stay soft the next day."""

MAX_CHARS = 1000


def main():
    # Output contract: write the recipe verbatim to
    # $MAKEFUN_OUTPUT_DIR/entry.txt (the grader reads that file back);
    # validate first so an over-length or non-ASCII recipe fails loudly
    # here instead of being silently rejected at grading time.
    text = RECIPE
    if not text.strip():
        print("error: recipe text is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: recipe is %d characters, over the %d limit; "
            "shorten the recipe instead of truncating" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if any(ord(ch) > 127 for ch in text):
        print("error: recipe contains non-ASCII characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
