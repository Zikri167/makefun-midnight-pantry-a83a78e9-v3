#!/usr/bin/env python3
"""Midnight pantry rescue card, version 3.

A single bowl of peanut noodles with chilli crisp and a crispy-edged
fried egg, assembled from things that tend to already be in the house.
The card text is baked in below as a list of lines, so every run is
deterministic and needs no network, files, or third-party packages.
"""

import os
import sys

LINES = [
    "Crispy Chilli Egg Peanut Noodles — 1 bowl, 9 minutes",
    "Need: 85g any noodles, 2 tbsp peanut butter or tahini, 1 tbsp soy sauce, 2 tsp vinegar or lime, 1 tsp sugar, 1-2 tsp chilli crisp, 1 egg, 1 tsp oil, 80g frozen peas if you have them.",
    "1. Sauce first, in your eating bowl: peanut butter, soy, vinegar, sugar, chilli. It should be a stiff paste.",
    "2. Boil noodles (and peas) until just tender, tasting 1 minute early. Add 120ml hot noodle water to the bowl; whisk to double-cream thickness.",
    "3. Drain well, toss in sauce 30 seconds, rest 1 minute. Too thick: water 1 tbsp at a time. Too thin: rest longer.",
    "4. Fry egg in hot oil 2 minutes until edges are crisp and yolk still runny. Salt lightly.",
    "5. Lay egg on top, break the yolk through as a second sauce. Taste: vinegar if rich, sugar if chilli bites.",
    "Pro tip: the runny yolk loosens peanut sauce without extra water — richness and gloss in one move.",
]


def build_card():
    """Join the baked-in lines into the finished card text."""
    return "\n".join(LINES) + "\n"


def validate(card):
    """Fail loudly if the card breaks the bounty format rules.

    Checks the 600-1000 character window, that the card spans
    several lines, and that the required Need line, numbered
    steps, and Pro tip line are all present.
    """
    if not 600 <= len(card) <= 1000:
        raise ValueError("card length %d outside 600-1000" % len(card))
    lines = card.splitlines()
    if len(lines) < 3:
        raise ValueError("card must be multi-line")
    if any(not line.strip() or line != line.strip() for line in lines):
        raise ValueError("card lines must not be blank or padded")
    if not card.endswith("\n") or card.endswith("\n\n"):
        raise ValueError("card must end with exactly one newline")
    if not lines[1].startswith("Need:"):
        raise ValueError("second line must be the Need: line")
    if not lines[-1].startswith("Pro tip:"):
        raise ValueError("last line must be the Pro tip: line")
    step_numbers = [
        int(line.split(".", 1)[0])
        for line in lines
        if line[:1].isdigit() and line[1:2] == "."
    ]
    if step_numbers != list(range(1, len(step_numbers) + 1)) or len(step_numbers) < 3:
        raise ValueError("steps must be numbered in order from 1")


def main():
    card = build_card()
    validate(card)
    sys.stdout.write(card)
    # If the runner provides an /output mount, drop a copy there too.
    if os.path.isdir("/output"):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
                fh.write(card)
        except OSError:
            pass


if __name__ == "__main__":
    main()
