"""One-line review of my own 2026, written for the make.fun bounty.

The line went through a small self-critique tournament: several candidate
reviews (a free-trial year that still charged me, a morning person whose
morning starts at noon, a bank balance checked four hundred times) were
compared pairwise on turn, specificity, and how cleanly they read aloud.
The planner-and-gym version won because the months make the broken
resolution concrete and the final word reframes both purchases at once.
"""

import os

REVIEW = (
    "Two stars: I bought a planner in January and a gym membership in "
    "February, and by March both were working beautifully as coasters."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
