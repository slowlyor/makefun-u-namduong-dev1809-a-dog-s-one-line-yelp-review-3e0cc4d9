"""A Dog's One-Line Yelp Review -- entry program.

Writes one short, funny Yelp review, written by a dog, to /output/entry.txt.
Deterministic, Python standard library only.
"""

import os

# One line, one dog's voice: the mailman, the door, and a job well done.
# Five stars because the dog loves its job -- the star rating is the joke.
REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 The mailman came to my door every day "
    "and I scared him off every time. I am the reason this house is safe. "
    "He never left a treat. I love my job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
