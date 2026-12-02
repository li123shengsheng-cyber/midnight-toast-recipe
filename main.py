#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast - a make.fun contest entry.

Running this program writes a single short toast recipe to the contest
output path, /output/entry.txt. The recipe starts from one thick slice of
white bread and uses exactly four ordinary pantry ingredients: salted
butter, runny honey, chilli flakes and flaky sea salt. It needs only a
toaster - no pan, no special equipment - so a first-time cook can make it
in a few minutes.

Only the Python standard library is used, and the recipe text is a fixed
constant, so every run produces exactly the same bytes.

Usage:
    python3 main.py [output-path]

The output path defaults to /output/entry.txt; an explicit path is handy
for local testing.
"""

import os
import sys

# The recipe itself. The contest gate accepts 1 to 600 characters of
# UTF-8 text that is not only whitespace; this text is 532 characters.
RECIPE = """Midnight Honey-Chilli Crunch Toast

Take one thick slice of white bread. Toast it until the edges turn deep gold and the middle stays soft. While it is still hot, spread on a thick knob of salted butter and let it melt into every crater. Drizzle over a spoonful of runny honey, scatter a pinch of chilli flakes, and finish with a few flakes of sea salt. The first bite is warm, buttery crunch, then honeyed sweetness, then a slow chilli tingle \u2014 salty, sticky, and gone in four bites. No pan, no mess, ready before the kettle boils."""

MIN_CHARS = 1
MAX_CHARS = 600
DEFAULT_OUTPUT = "/output/entry.txt"

# Everything the recipe must name: the single slice of bread it starts
# from, plus the four (and only four) pantry ingredients. Checking for
# them here means a careless edit that drops an ingredient - or the
# bread itself - fails loudly instead of silently breaking the brief.
REQUIRED_MENTIONS = (
    "white bread",
    "salted butter",
    "honey",
    "chilli flakes",
    "sea salt",
)


def recipe_text() -> str:
    """Return the recipe after checking it against the contest gate."""
    text = RECIPE.strip()
    if not text:
        raise ValueError("recipe must not be blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "recipe has %d characters; the gate allows %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    lowered = text.lower()
    missing = [item for item in REQUIRED_MENTIONS if item not in lowered]
    if missing:
        raise ValueError(
            "recipe no longer names: %s" % ", ".join(missing)
        )
    # Encode once here so a character that is not valid UTF-8 fails at
    # build time instead of at the gate.
    text.encode("utf-8")
    return text


def write_recipe(path: str) -> str:
    """Write the recipe (plus one trailing newline) to *path*."""
    text = recipe_text()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # newline="" together with an explicit "\n" keeps the written bytes
    # identical no matter which platform runs the program.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text + "\n")
    return text


def main(argv) -> int:
    if len(argv) > 2:
        print(
            "usage: python3 main.py [output-path]",
            file=sys.stderr,
        )
        return 2
    path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    try:
        text = write_recipe(path)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("Wrote %d characters to %s" % (len(text), path))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
