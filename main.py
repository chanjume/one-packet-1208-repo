"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Crack a 63\u00b0C onsen egg over the noodles, add 5ml toasted sesame oil "
    "and charred scallions \u2014 the yolk turns the broth silk-gold and the "
    "scorched onion crackles like bacon."
)


def main():
    # Gate: the sealed scorer requires 1-180 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
