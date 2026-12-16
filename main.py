"""Kitchen Perfumery entry: a Bleu de Chanel-inspired DIY perfume recipe.

Writes one short recipe in grams to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the kit requires.
The gate allows 1 to 800 characters; this entry is well under that.
"""

import os

# The recipe, one line at a time so it stays easy to read and edit.
# Oils: 1.2 + 0.4 + 1.0 + 0.7 + 1.1 + 1.0 + 0.6 = 6.0 g (20% of the batch).
# With 24.0 g of perfumer's alcohol the batch totals exactly 30.0 g.
ENTRY_LINES = [
    "Bleu de Chanel-inspired kitchen perfume: 30.0 g, 7 notes, 20% oils, 14 days.",
    "Needs: a 0.1 g scale, a clean 30 ml glass spray bottle, essential oils, perfumer's alcohol.",
    "Top: lemon 1.2 g, mint 0.4 g. Heart: grapefruit 1.0 g, ginger 0.7 g. "
    "Base: cedarwood 1.1 g, sandalwood 1.0 g, incense 0.6 g. "
    "Oils total 6.0 g; add perfumer's alcohol 24.0 g (30.0 g in all).",
    "1) Weigh the base oils into the bottle first, then heart, then top; swirl 10 seconds. "
    "2) Add the alcohol, cap and shake 30 seconds. "
    "3) Label the bottle with the date, then macerate 14 days in a dark, cool cupboard, "
    "shaking once a day for the first week; sniff on day 7 and spray from day 14.",
    "Patch test: dab 1 drop on your inner elbow, wait 24 hours, "
    "and do not wear it if the skin turns red or itchy.",
]


def build_entry():
    """Join the recipe lines into the single entry text."""
    return "\n".join(ENTRY_LINES)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())
    print(f"wrote {entry_path}")


if __name__ == "__main__":
    main()
