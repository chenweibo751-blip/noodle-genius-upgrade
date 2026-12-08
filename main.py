#!/usr/bin/env python3
"""Write the one-sentence entry for One Packet, One Genius Upgrade."""

from pathlib import Path

ENTRY = (
    "Finish instant noodles with a teaspoon of mayu—garlic fried in "
    "sesame oil to mahogany-black—and the steam turns smoky-sweet as "
    "dark broth clings silkily to every springy strand."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 180 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
