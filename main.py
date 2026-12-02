#!/usr/bin/env python3
"""Write the Garlic-Chicken Fried Rice recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib-only and deterministic. Self-checks on every run: the output is
valid UTF-8, 1-1000 characters, not only whitespace, with no trailing
whitespace, and byte-identical to the recipe text below when read back.
Exits non-zero if any check fails.
"""

import os
import sys

RECIPE = """Garlic-Chicken Fried Rice

Use 3 cups cold day-old jasmine rice. Sauce first: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white pepper.

Dice 200 g chicken thigh; toss with 1 tsp soy, 1 tsp cornstarch. Beat 2 eggs.

Heat a wok on high until smoking, 1 tbsp oil. Fry the chicken 3 min until golden; set aside. Add oil, scramble the eggs 30 sec, remove.

More oil, then 4 cloves garlic, 1 tbsp ginger, 3 spring onions, 30 sec. Add 1 cup frozen peas and carrots, 1 min. Tip in the rice, press flat, leave 1 min so it crisps and smokes.

Pour the sauce around the edge so it sizzles and caramelises, toss 2 min. Fold the chicken and egg back in, toss 1 min, top with spring onion.

Variations: prawns with chilli flakes; or mushrooms and edamame, extra oyster sauce, for a veggie version.

Tips: cold rice only, fresh rice steams and clumps. Never crowd the wok. Keep heat at max and let the rice sit still to catch the char."""

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Self-checks before writing.
    if not 1 <= len(RECIPE) <= 1000:
        print(
            f"error: recipe is {len(RECIPE)} characters, must be 1-1000",
            file=sys.stderr,
        )
        return 1
    if not RECIPE.strip():
        print("error: recipe is only whitespace", file=sys.stderr)
        return 1
    if RECIPE != RECIPE.rstrip():
        print("error: recipe has trailing whitespace", file=sys.stderr)
        return 1

    data = RECIPE.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare bytes and text.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: round-trip bytes differ", file=sys.stderr)
        return 1
    if back.decode("utf-8") != RECIPE:
        print("error: decoded text differs", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(RECIPE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
