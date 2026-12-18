#!/usr/bin/env python3
# Entry: an umbrella blaming its owner for vanishing in a cab over another's coffee cup.
"""The funniest one-line excuse your umbrella gave for vanishing in the rain."""

import os


def main():
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(
            "You left me in a cab where someone's using my ribs to hold their coffee — don't worry, they're a better owner than you."
        )


if __name__ == "__main__":
    main()
