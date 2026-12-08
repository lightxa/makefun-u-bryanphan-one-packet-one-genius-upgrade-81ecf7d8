#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - variant 2.

Writes a single vivid sentence to /output/entry.txt naming the one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

Upgrade: frozen dumplings dropped into the pot as the noodles finish.
The dumplings cook in the same broth, so their skins turn silky, their
savoury filling seasons the soup from the inside, and the packet reads
as a bowl of wonton noodle soup instead of plain instant noodles.
"""

ENTRY = (
    "Frozen dumplings dropped in as the noodles finish turn the packet "
    "into wonton soup: silky skins, porky juices bleeding into the "
    "broth, each spoonful rich and restaurant-worthy."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only whitespace"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
