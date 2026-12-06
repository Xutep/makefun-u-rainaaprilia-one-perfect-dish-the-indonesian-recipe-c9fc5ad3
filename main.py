#!/usr/bin/env python3
"""One Perfect Dish: Pempek Palembang.

A small deterministic program whose output is one concrete Indonesian
recipe: the dish, its ingredients with amounts, and clear steps a home
cook can follow. Running it writes the recipe text to /output/entry.txt
(or $ENTRY_OUTPUT when set, for local testing).

Stdlib only. No randomness, no clock, no network: the same input always
produces the same bytes.
"""

import os

TITLE = "Pempek Palembang \u2014 springy fried fish cakes drowned in tangy-spicy cuko."

SERVES = "Serves 4."

FISH_CAKES = [
    "500 g tenggiri (Spanish mackerel) fillet, minced",
    "250 g sagu flour",
    "2 eggs, beaten",
    "4 garlic cloves, minced",
    "1 tsp salt",
    "1/2 tsp white pepper",
    "150 ml ice water",
]

CUKO = [
    "200 g palm sugar",
    "500 ml water",
    "5 bird's eye chillies",
    "4 garlic cloves",
    "2 tbsp tamarind pulp",
    "1 tsp salt",
    "1 tbsp vinegar",
]

STEPS = [
    "Mix fish, garlic, salt, pepper and ice water until sticky and smooth.",
    "Fold in the sagu gently \u2014 overworking turns it tough. "
    "Shape into lenjer logs, or kapal selam with a whole raw egg tucked "
    "inside.",
    "Boil in salted water for 10 minutes until they float and turn opaque.",
    "Drain, cool, then deep-fry at 170\u00b0C for about 3 minutes until golden "
    "and crisp outside, springy inside.",
    "Simmer the cuko ingredients for 10 minutes; strain.",
    "Serve sliced, drowned in warm cuko, with diced cucumber and yellow "
    "noodles. Crisp, chewy, sour, sweet and hot all at once \u2014 "
    "Palembang in a bowl.",
]

MAX_CHARS = 1000


def render_recipe() -> str:
    """Assemble the recipe text from its parts, in a fixed order."""
    lines = [TITLE, "", SERVES]
    lines.append("Fish cakes: " + "; ".join(FISH_CAKES) + ".")
    lines.append("Cuko: " + "; ".join(CUKO) + ".")
    lines.append("")
    lines.extend(STEPS)
    return "\n".join(lines) + "\n"


def main() -> None:
    text = render_recipe()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "recipe must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("recipe must not be only whitespace")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
