"""One Packet, One Genius Upgrade — make.fun entry.

The program holds one fixed line and writes it, byte-exact with no
trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "Boil the noodles in half the water so the broth reduces ",
    "to a glossy glaze that coats every strand, salty, rich ",
    "and twice as concentrated.",
]
LINE = "".join(PARTS)
assert 1 <= len(LINE) <= 180, "entry line must be 1-180 characters"

# The harness sets MAKEFUN_OUTPUT_DIR; default to /output when unset so
# the program also runs unchanged from a plain local checkout.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
