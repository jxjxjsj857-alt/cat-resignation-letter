"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line (25 words) to /output/entry.txt.
The workplace mapping does the joke's work: the food bowl is a cafeteria
whose portions are theatrical (a cat can see the bottom, therefore it is
starving), the litter box is a bathroom cleaned only under protest, and
the closing sting is every owner's quiet fear -- the neighbor who feeds
the cat better.
"""

import os

LINE = (
    "Dear Management, I resign effective immediately: cafeteria portions "
    "are purely theatrical, my bathroom is cleaned under protest, and the "
    "neighbor's bowl is never merely decorative."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "resignation must be at most 25 words"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "resignation must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
