#!/usr/bin/env python3
"""Entry for Your Game Character's One-Line Yelp Review of How You Play."""

import os
import sys

ENTRY = "★☆☆☆☆ He saved 99 elixirs for a harder boss, let me die to this one 47 times, then looted my corpse for the 100th. Would not be controlled again."

# The load-bearing beats, in order: the one-star verdict, the hoard kept
# for a harder boss, the 47 deaths that hoard bought, the corpse looted
# for the 100th elixir, and the Yelp sign-off.
RATING = "★☆☆☆☆"
HOARD = "saved 99 elixirs for a harder boss"
DEATHS = "let me die to this one 47 times"
CORPSE_LOOT = "looted my corpse for the 100th"
SIGN_OFF = "Would not be controlled again."

REQUIRED = (RATING, HOARD, DEATHS, CORPSE_LOOT, SIGN_OFF)


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry is %d chars; gate is 1-199" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not carry control characters")
    if "  " in text:
        raise ValueError("entry must not carry doubled spaces")
    if not text.startswith(RATING + " "):
        raise ValueError("entry must open with the star rating")
    # The verdict is exactly one filled star against four empty ones:
    # a second filled star would soften a review that means to sting.
    if text.count("★") != 1 or text.count("☆") != 4:
        raise ValueError("rating must be one filled star and four empty stars")
    if not text.endswith("."):
        raise ValueError("entry must end as one finished sentence")
    position = -1
    for segment in REQUIRED:
        found = text.find(segment, position + 1)
        if found < 0:
            raise ValueError("entry must carry, in order, the segment: %s" % segment)
        position = found
    # The numbers carry the joke and must land in this order: 99 elixirs
    # hoarded, 47 deaths endured, then the corpse looted for the 100th,
    # which is exactly the hoard plus one.
    hoard_at = text.find("99")
    deaths_at = text.find("47")
    hundredth_at = text.find("100th")
    if not -1 < hoard_at < deaths_at < hundredth_at:
        raise ValueError("numbers must run 99, then 47, then 100th")
    if 99 + 1 != 100:
        raise ValueError("the looted elixir must complete the hundred")
    text.encode("utf-8")
    return text


def main():
    check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print("entry ready: %d chars at %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
