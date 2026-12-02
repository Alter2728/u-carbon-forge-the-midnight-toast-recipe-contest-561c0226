#!/usr/bin/env python3
"""Write the selected Midnight Toast recipe to entry.txt.

The local judge filter ranked this candidate first at 76/100. The program is
deterministic and uses only the Python standard library.
"""

import os
from pathlib import Path


RECIPE = (
    "Hot Honey Cheese Toast. Bread: 1 thick slice of sourdough. "
    "Ingredients: 1 tbsp butter, 1/3 cup shredded mozzarella, 1 tsp honey, "
    "a pinch of chili flakes. Toast the bread until golden. Butter it edge "
    "to edge, pile on the mozzarella, and return it to a toaster oven or "
    "lidded pan for 1-2 minutes, until the cheese slumps and bubbles. "
    "Drizzle with honey, scatter the chili flakes, and eat while the cheese "
    "still pulls. Salty, sweet, and warm with heat on a shattering crust."
)


def validate_recipe(text: str) -> None:
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if not 1 <= len(text) <= 600:
        raise ValueError(f"recipe is {len(text)} characters; gate allows 1-600")
    if "1 thick slice" not in text:
        raise ValueError("recipe must name its single slice of bread")

    ingredient_text = text.split("Ingredients:", 1)[1].split(".", 1)[0]
    ingredients = [item.strip() for item in ingredient_text.split(",") if item.strip()]
    if len(ingredients) != 4:
        raise ValueError(f"recipe lists {len(ingredients)} ingredients; expected 4")
    if len(text.splitlines()) != 1:
        raise ValueError("recipe must stay on one line")


def main() -> None:
    validate_recipe(RECIPE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
