#!/usr/bin/env python3
"""Write the Veranda at Five inspired-by perfume recipe to entry.txt."""

import os
import sys
from pathlib import Path

RECIPE = """Veranda at Five — inspired by Coco Mademoiselle, not Chanel's formula
Makes one 10 ml roller, mixed in an afternoon.
You need: a 10 ml roller bottle, fractionated coconut oil, a teaspoon, and small craft fragrance/essential oils below.
1. Pour 8 ml coconut oil (about 1.5 teaspoons) into the bottle.
2. Base first: 4 drops white musk, 3 vanilla, 2 patchouli, 1 vetiver. Roll between your palms.
3. Heart next: 4 drops May rose, 3 jasmine, 2 lychee.
4. Top last: 3 drops Sicilian orange, 4 bergamot; save 2 orange drops.
5. Cap, roll 10 seconds, rest 2 hours (no long maceration), add the saved orange, top up with coconut oil, shake.
Building upside down and splitting the orange keeps citrus bright over a rosy-lychee heart and soft musky-vanilla dry-down. Patch-test first.
"""


def target_path():
    if len(sys.argv) > 1:
        given = Path(sys.argv[1])
        return given if given.suffix == ".txt" else given / "entry.txt"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_recipe(text):
    size = len(text)
    if not 1 <= size <= 800:
        raise ValueError(f"recipe must be 1-800 characters, got {size}")
    if not text.strip():
        raise ValueError("recipe must not be only white space")
    return size


def main():
    check_recipe(RECIPE)
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RECIPE, encoding="utf-8")
    written = destination.read_text(encoding="utf-8")
    if written != RECIPE:
        raise RuntimeError("read-back does not match the recipe written")
    check_recipe(written)
    print(written, end="")


if __name__ == "__main__":
    main()
