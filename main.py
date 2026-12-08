"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Pure stdlib, deterministic, no network access.
"""

ENTRY = (
    "A spoonful of smoky black garlic oil sizzled into the broth turns it "
    "dark, glossy and fragrant, each strand slick with charred, nutty depth "
    "and a whisper of bitter caramel."
)


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1 to 180 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    """Write the validated entry to /output/entry.txt."""
    text = validate(ENTRY)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print("characters: %d" % len(text))


if __name__ == "__main__":
    main()
