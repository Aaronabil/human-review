#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins entry: one funny line in a disappointed customer reviewing being human.

Deterministic: the grader must get the same output every run, so the
line is fixed. Picked from five original candidates by scoring wit
first, then voice fit, then the twist.

Constraints: one sentence, 25 words or fewer, closing with a star rating. English, no links.
Stdlib only, no dependencies, no network, no model call.
"""

import os

# Scores are wit / voice / twist, each out of 10.
LINES = [
    # 7 / 7 / 6: clean, but battery-life angle is well worn.
    "Great graphics, terrible battery life, and the tutorial never actually ends: 2/5 stars.",
    # 9 / 9 / 9: re-read against the brief; maintenance list escalates
    # to the shower, then the planet twist earns the 3/5 rating.
    "Needs food, water, sleep and praise daily or it cries in the shower, yet somehow runs the whole planet: 3/5 stars.",
    # 7 / 8 / 7: knees detail specific, manual closer is familiar.
    "Amazing senses, but the knees expire early and nobody included a manual: 3/5 stars.",
    # 8 / 8 / 7: 3 a.m. wall stare is vivid, ending slightly flat.
    "You must feed it, rest it and socialize it or it stares at walls at 3 a.m.: 2/5 stars.",
    # 7 / 7 / 7: neat contrast, less concrete than the winner.
    "Excellent brain, fragile packaging, and feelings that update without asking: 3/5 stars.",
]

BEST_INDEX = 1


def main() -> None:
    line = LINES[BEST_INDEX]
    assert "\n" not in line, "line must be one line"
    assert len(line) <= 200, "line must be at most 200 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
