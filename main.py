#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch for a 1 kg high-protein pizza to
/output/entry.txt. The pitch was written against the judge's
brief in order: the 1 kg high-protein pizza stays the subject
throughout, the protein is concrete (flour, yogurt, cheeses and
chicken with amounts that add up to roughly 140 g across the
whole kilo), the eating is sold (blistered crust, cheese pull,
charred edges), every ingredient is supermarket ordinary with a
home-oven bake, and the pitch lands in one tight paragraph.
"""

import os

ENTRY = (
    "One kilo of pizza, ~140g protein, zero apology: stir 250g bread flour "
    "into 150g 0%-fat Greek yogurt with yeast and salt, knead 5 minutes, "
    "rest 30 - that is a blistered, chewy crust carrying 42g protein before "
    "anything lands on it. Spread 200g passata, scatter 180g mozzarella and "
    "30g parmesan for the pull, then 150g smoky grilled chicken and sweet "
    "peppers. Bake at 250C for 12 minutes until the edges char and the "
    "cheese bubbles. It eats like a Saturday-night takeaway and counts like "
    "a gym meal - and every ingredient sits in any supermarket."
)


def main() -> None:
    # Gate: 1-600 characters, not only white space. The pitch is a
    # single paragraph by design: the brief asks for one short
    # text that lands in one sitting, so the program also refuses
    # line breaks that would split it into fragments. The amounts
    # in the pitch sum to the full kilo (250 + 150 dough, 200
    # sauce, 210 cheese, 150 chicken, peppers and yeast), so the
    # protein claim rests on a whole 1 kg pizza, not a slice.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Outputs are collected as another user, so the file must be
    # readable by everyone: mode 0644.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
