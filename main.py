"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Exactly three short steps, gate 280 characters. The order is the
technique: stop the cooking and never stir (stirring folds the
scorch through the whole pot), lift only the pale layer, let bread
absorb the smoke under a lid, then finish with butter and salt so
the rescued rice tastes deliberate rather than salvaged. The
scorched crust stays in the pot; it is the only casualty.
"""
import os

ENTRY = ("1. Off the heat; don't stir. Scoop only the pale top layer "
         "into a clean bowl, leaving the scorched crust behind.\n"
         "2. Lay white bread slices on top, cover 10 minutes — they "
         "soak up the smoky smell.\n"
         "3. Fluff with a fork, add butter and a pinch of salt, and "
         "serve.")

MAX_CHARS = 280


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY.count("\n") == 2
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
