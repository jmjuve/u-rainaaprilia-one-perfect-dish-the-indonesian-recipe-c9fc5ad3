#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty — emit the entry text.

Reads nothing, writes one file. The recipe lives below as a single
constant; the script checks it against the bounty gate (UTF-8 text,
1-1000 characters, not only white space) and drops it into the directory
named by MAKEFUN_OUTPUT_DIR (or /output when that variable is unset).
"""

import os
from pathlib import Path

RECIPE = (
    "NASI GORENG KAMPUNG \u2014 the 10-minute fried rice that ends arguments.\n"
    "Serves 2. Ingredients: 2 plates cold day-old rice; 2 eggs; 3 shallots, "
    "sliced; 3 garlic cloves, minced; 2 red chillies, sliced; 1 tbsp kecap "
    "manis; 1 tsp soy sauce; 1 tsp shrimp paste (terasi), toasted; "
    "2 spring onions, chopped; 1 lime wedge; krupuk and sliced cucumber "
    "to serve; 2 tbsp oil; salt.\n"
    "Heat oil in a wok until it shimmers. Fry shallots, garlic and chillies "
    "1 minute until fragrant. Push aside, scramble the eggs, then stir in "
    "the terasi. Add rice, breaking every clump, and fry on high heat "
    "3 minutes until each grain is separate and lightly smoky. Pour in kecap "
    "manis and soy sauce, toss until every grain glistens dark gold. Taste: "
    "it should be salty, sweet, and just hot enough to make you reach for "
    "the lime. Serve piled high with spring onions, krupuk, cucumber, and a "
    "fried egg on top if you are feeling generous. Eat standing at the stove "
    "\u2014 it never tastes as good cold."
)

LOWER = 1
UPPER = 1000


def check_gate(text):
    """Refuse any text the bounty gate would refuse."""
    if not text.strip():
        raise ValueError("entry is blank")
    size = len(text)
    if size < LOWER or size > UPPER:
        raise ValueError(f"entry is {size} chars, gate wants {LOWER}-{UPPER}")
    blob = text.encode("utf-8")
    if blob.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8")
    if "NASI GORENG" not in text:
        raise ValueError("entry names no dish")
    if "kecap manis" not in text:
        raise ValueError("entry names no kecap manis")
    return text


def run():
    """Gate-check, write entry.txt (mode 0644), read it back and re-check."""
    text = check_gate(RECIPE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    # Read-back: the file on disk must be exactly the gated recipe.
    if check_gate(target.read_text(encoding="utf-8").rstrip("\n")) != text:
        raise ValueError("read-back entry differs from the gated recipe")


if __name__ == "__main__":
    run()
