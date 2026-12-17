#!/usr/bin/env python3
"""Midnight pantry rescue card — everything from the cupboard.

One pan, no shopping: crispy tuna rice cakes built from a rice
pouch, a small tuna can, and whatever crumbs the cupboard offers.
Standard library only; the card is printed and written to entry.txt.
"""
import os

CARD = (
    ("3 A.M. PANTRY RESCUE: CRISPY TUNA RICE CAKES",),
    ("Serves 1 hungry human. No shopping, no shame, one pan.",),
    ("INGREDIENTS (cupboard only)",),
    (
        "- 1 pouch microwave rice (250 g), or 1 cup instant rice + 1 cup boiling water",
        "- 1 small can tuna in oil (95 g); drain it, but keep 1 tbsp of the oil",
        "- 2 tbsp flour + 2 tbsp canned-bean liquid (the binder)",
        "- 1 tsp soy sauce, 1/2 tsp chilli flakes, 1/4 tsp black pepper",
        "- 3 tbsp crushed crackers or instant-noodle crumbs, for the crust",
    ),
    ("Ratio to remember: 2 parts rice : 1 part tuna : 1 part crunch.",),
    ("METHOD",),
    (
        "1. Mash everything except the crumbs with a fork until it holds a ball.",
        "2. Shape 4 flat cakes, about 1 cm thick; press the crumbs onto both faces.",
        "3. Fry in the reserved tuna oil over medium heat, 3 minutes per side, until edges crackle.",
        "4. Rest 60 seconds — the crust sets while the middle stays steamy.",
    ),
    ("PRO TIP: Bottled lime on top makes it taste planned.",),
    ("Eat at the counter, straight off the spatula.",),
)


def render():
    """Flatten the card's sections into one printable block."""
    return "\n".join(line for section in CARD for line in section)


def main():
    card = render()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out is None:
        out = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(card + "\n")
    print(card)
    print(f"\n[{len(card)} characters]")


if __name__ == "__main__":
    main()
