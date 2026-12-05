#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line (at most 280 characters) promoting Indonesia to the
world to /output/entry.txt. Deterministic, standard library only, no
network access, no API keys.
"""

import os

LINE = (
    "Ride a horse through Mount Bromo's sea of mist at sunrise, "
    "eat rendang from a Padang street stall at noon, then snorkel Raja Ampat's "
    "coral gardens at dusk \u2014 Indonesia is the one trip you'll measure "
    "every other trip against."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
