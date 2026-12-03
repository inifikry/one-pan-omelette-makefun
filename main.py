#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe as plain text to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only, fully deterministic: the same text is
written on every run.
"""

import os

RECIPE = """ONE-PAN OMELETTE

3 large eggs, 1 tbsp butter, 2 tbsp milk, 1/4 tsp salt, a pinch of pepper, 30 g cheddar, 2 tbsp diced ham, 1 tbsp chives.

1. Whisk the eggs, milk, salt and pepper for 30 seconds until frothy.
2. Melt the butter in a 20 cm pan over medium heat until foaming, about 1 minute.
3. Pour in the eggs, stir gently for 20 seconds, then leave to set for 30 seconds.
4. Scatter the cheese and ham over one half. Cook 30 seconds more on medium-low until set and glossy.
5. Fold the empty half over, slide onto a plate, scatter the chives and serve.

VARIATIONS: (1) Mushroom and Swiss: use 3 tbsp sauteed mushrooms and Swiss instead of ham and cheddar. (2) Mediterranean: swap the ham for 2 tbsp feta, add 3 halved cherry tomatoes and oregano.

TIPS: (1) Keep the heat medium or lower; high heat makes rubbery eggs. (2) Take the pan off the heat just before the eggs look done; they finish on the plate. (3) Whisk until mixed and never overbeat, so the omelette stays fluffy and golden.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
