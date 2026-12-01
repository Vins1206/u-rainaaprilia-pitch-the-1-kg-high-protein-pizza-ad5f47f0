"""Pitch the 1 kg High-Protein Pizza.

Writes the winning pitch to /output/entry.txt.
Pure stdlib, no network, no arguments.
"""

import os

PITCH = (
    "Listen for the crunch. This 1 kg high-protein pizza starts with a yoghurt "
    "crust \u2014 200g flour, 150g Greek yoghurt \u2014 rolled thin, baked hot until "
    "the base crackles. Then tomato sauce, 250g garlicky chicken, 120g mozzarella "
    "pulling in long strings and 30g salty parmesan. That's about 150g protein in "
    "the kilo, every slice pulling its weight, with nothing powdered or faked. "
    "One tray, one home oven, 25 minutes from mixing bowl to first bite. It is "
    "not diet pizza. It is pizza, a whole kilo of it, that happens to be packed "
    "with protein."
)


def main() -> None:
    # Gate: the sealed scorer requires 1-600 UTF-8 characters, not only
    # whitespace. Our pitch is 534 characters, comfortably inside the gate.
    assert 1 <= len(PITCH) <= 600, f"pitch length {len(PITCH)} outside 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote /output/entry.txt ({len(PITCH)} characters)")


if __name__ == "__main__":
    main()
