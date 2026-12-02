"""Sell Sunscreen to a Vampire — one-line pitch.

The pitch sells SPF 100 to a vampire by showing, not telling: a named
vampire (Count Orlok, 583) does the one thing vampires never do — sit in
the sun — and leaves a five-star review as the receipt.
"""

import os

ENTRY = (
    "SPF 100, vampire-tested: Count Orlok, 583, watched his first sunrise "
    "in 400 years from a beach chair \u2014 then wrote a five-star review "
    "titled 'Finally, a tan.'"
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
