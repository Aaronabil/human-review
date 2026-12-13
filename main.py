"""One-line review of being human: pick the funniest candidate and write it out."""

import os

# Scoring notes (wit / voice / twist, each out of 5), re-ranked after a second read:
# 0: wit 3, voice 3, twist 2 - relatable but the phone joke is well worn.
# 1: wit 4, voice 4, twist 4 - the rice-versus-binge contrast is stronger than first scored.
# 2: wit 5, voice 5, twist 5 - daily-maintenance list, shower cry, then running the planet; the 3/5 stars is the perfect deadpan closer.
# 3: wit 3, voice 4, twist 3 - cute review framing, but the battery twist is predictable.
# 4: wit 4, voice 3, twist 4 - sharp observation, though the voice feels a bit generic.
# Winner stays index 2: it is the only candidate that sounds like an actual product review.
CANDIDATES = [
    "Comes with a brain that can split atoms, yet loses every staring contest with a phone at 2 a.m.",
    "A walking contradiction: too tired to cook rice, somehow awake enough to binge a whole season.",
    "Needs food, water, sleep and praise daily or it cries in the shower, yet somehow runs the whole planet: 3/5 stars.",
    "Great graphics, terrible battery life, and the tutorial lasts about eighteen years.",
    "Spends half its life earning money to buy things that save time it then spends worrying.",
]

BEST_INDEX = 2
MAX_CHARS = 180


def main():
    line = CANDIDATES[BEST_INDEX]
    assert "\n" not in line
    assert len(line) <= MAX_CHARS, f"line too long: {len(line)} > {MAX_CHARS}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
