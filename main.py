"""Pitch the 1 kg High-Protein Pizza.

Writes the pitch text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure stdlib, deterministic: the same bytes on every run.

Gate: 1-600 characters. This pitch is 599 characters.
"""

import os

ENTRY = (
    "One kilo of pizza, 130 grams of protein. The base is 300 g flour folded "
    "with 200 g Greek yogurt \u2014 soft, chewy, no yeast wait. Spread 150 g tomato "
    "passata, then 150 g low-fat mozzarella and 150 g sliced chicken breast, "
    "plus one egg cracked on top before it hits a 240\u00b0C oven for 12 minutes. "
    "That is 1,000 g on the scales and about 130 g of protein: the yogurt and "
    "chicken do the heavy lifting, the cheese melts like it means it, and the "
    "crust still crisps. It feeds two hungry people or one very committed one, "
    "costs less than takeaway, and tastes like pizza night, not a punishment. "
    "Bake it tonight."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
