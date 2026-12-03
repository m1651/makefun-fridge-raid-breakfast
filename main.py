#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes the finished recipe to /output/entry.txt.

The protein figure is computed from the ingredient table below, so the
number in the text always matches the ingredients listed.
"""

import os

# (name, amount, protein_g) -- rough values per the brief's guidance:
# egg ~6 g each, oats ~13 g/100 g, Greek yogurt ~10 g/100 g,
# cheddar ~7 g/30 g, bread ~4 g/slice, frozen mixed veg ~2 g/100 g.
INGREDIENTS = [
    ("2 eggs", 12.0),
    ("40 g rolled oats", 5.2),
    ("100 g Greek yogurt", 10.0),
    ("30 g grated cheddar", 7.5),
    ("1 big handful (about 100 g) frozen mixed veg", 2.0),
    ("1 slice of bread", 4.0),
]

PROTEIN_TOTAL = sum(p for _, p in INGREDIENTS)
PROTEIN_ROUNDED = int(round(PROTEIN_TOTAL))  # ~41 g

TEXT = f"""THE FRIDGE-RAID POWER STACK
10 minutes - 1 serving - 1 pan

A crispy oat-and-egg skillet pancake loaded with hot frozen veg and melted cheddar, finished with cool yogurt. Everything a student fridge already holds.

Ingredients
- 2 eggs
- 40 g rolled oats
- 100 g Greek yogurt
- 30 g grated cheddar
- 1 big handful (about 100 g) frozen mixed veg
- 1 slice of bread
- 1 tsp oil, salt, pepper, pinch of paprika

Steps
1. Heat the oil in a pan over medium heat. Add the frozen veg and cook 2 minutes until sizzling.
2. Whisk the eggs, oats, half the yogurt, salt and pepper in a mug.
3. Pour over the veg, scatter the cheddar on top and cook 3 minutes until the base sets and the edges crisp.
4. Fold in half like an omelette and cook 1 more minute. Toast the bread while it cooks.
5. Slide onto a plate, top with the rest of the yogurt, dust with paprika and eat hot.

Protein: roughly {PROTEIN_ROUNDED} g per serving (eggs ~12 g + oats ~5 g + yogurt ~10 g + cheddar ~8 g + bread ~4 g + veg ~2 g).
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
