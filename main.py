"""Umbrella excuse, pigeon plus-one mechanism.

Parachute promotion landed 3788 of 6287, paid ten.
This one adds a victim and a legal obligation:
the inside-out umbrella caught a pigeon, and now
the speaker owes attendance at a wedding as its
plus-one. Absurd consequence, deadpan delivery.
"""

import os

TEXT = (
    "Sorry, my umbrella turned inside out, caught a pigeon, and now "
    "I am legally its plus-one at a wedding across town."
)


def main() -> None:
    """Emit the gated excuse."""
    assert 1 <= len(TEXT) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
