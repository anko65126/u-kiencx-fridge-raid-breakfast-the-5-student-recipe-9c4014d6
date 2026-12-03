"""The 6:58 Omelette Wrap.

A ten-minute, high-protein breakfast a student can cook from a basic
fridge: eggs, oats, yogurt, a wrap and the frozen spinach that has
lived in the freezer since September. One pan, one hob, no equipment
beyond a fork and a willingness to eat over the sink. The program
writes the whole recipe to /output/entry.txt.
"""

import sys
from pathlib import Path

RECIPE = """The 6:58 Omelette Wrap

Ingredients: 2 eggs, 40 g rolled oats, 100 g Greek yogurt, 1 tortilla wrap, 30 g frozen spinach, 1 tsp butter, salt and pepper.

1. Melt the butter in a pan over medium heat and wilt the frozen spinach for 1 minute.
2. Whisk the eggs with the oats and a pinch of salt, pour over the spinach and stir for 2 minutes until just set.
3. Warm the wrap in the pan for 20 seconds while the eggs finish.
4. Spoon the yogurt down the middle of the wrap, pile the eggs on top and roll it up.
5. Eat it over the sink like every student since 1987.

Protein: about 31 g per serving. Total time: 9 minutes, which leaves 1 minute to pretend this was the plan all along."""

DESTINATION = Path("/output/entry.txt")


def check_text(text):
    """The gate: 1 to 1000 characters, not blank."""
    body = text.strip()
    if not body:
        raise ValueError("entry must not be blank")
    if not 1 <= len(body) <= 1000:
        raise ValueError("entry is %d chars, gate allows 1-1000" % len(body))
    return body


def main(where):
    body = check_text(RECIPE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(body + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != body + "\n":
        raise ValueError("round trip mismatch: file does not hold the recipe")
    print("wrote %s (%d chars)" % (where, len(body)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
