"""Donut Duel: Recipes Go Head to Head.

A complete donut recipe, 1 to 1000 characters: exact ingredient amounts,
a step-by-step method with times and temperatures, and a glaze. Classic
yeasted ring donuts with a brown butter glaze. Ratios are standard for a
light, cooked-through ring: enough yeast and a full hour's rise, a short
fry at 175C, and a glaze made from real butter.
"""

import os

MESSAGE = (
    "Brown Butter Glazed Ring Donuts\n\n"
    "Dough: 300g bread flour, 7g instant yeast, 40g sugar, 5g salt, 120ml "
    "warm milk, 1 egg, 40g soft butter. Mix, knead 8 min until smooth. "
    "Rise 1 hr until doubled. Roll to 1.5cm, cut 8 rings with an 8cm "
    "cutter, rest 30 min. Fry in 175C oil, 60-75 sec per side, until "
    "golden. Drain on paper.\n\n"
    "Glaze: 100g icing sugar, 30g brown butter, 2 tbsp milk, pinch salt. "
    "Whisk smooth, dip warm donuts, set 10 min."
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-1000 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"message must be 1-1000 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
