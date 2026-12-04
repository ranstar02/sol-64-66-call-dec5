#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one short Solana price call for tomorrow (5 Dec 2026) to
/output/entry.txt: a tight price range, the market thesis behind it,
and a checkable invalidation level.
"""

import os

ENTRY_TEXT = (
    "SOL $64\u2013$66 at 21:00 WIB, 5 Dec 2026: the 3 Dec flush to $62.35 "
    "found buyers, but the bounce stalled at $70.90 and faded to $66.50 "
    "with SOL down 29% in a month, so sellers still own the tape. "
    "Invalid if SOL closes above $71.40, the 24-hour high \u2014 that would "
    "prove the low is in."
)


def sentence_count(text: str) -> int:
    """Count sentences: a sentence ends at '. ' followed by an uppercase
    letter (decimal points like $62.35 are followed by a digit, not a
    capital), plus the final sentence."""
    count = 1
    for i, ch in enumerate(text):
        if ch == "." and text[i + 1 : i + 2] == " ":
            nxt = text[i + 2 : i + 3]
            if nxt.isupper():
                count += 1
    return count


def main() -> None:
    # Mirror the competition gate: UTF-8, 1-300 chars, not only whitespace,
    # and one or two sentences.
    assert 1 <= len(ENTRY_TEXT) <= 300, (
        f"entry must be 1-300 chars, got {len(ENTRY_TEXT)}"
    )
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    assert sentence_count(ENTRY_TEXT) in (1, 2), (
        f"entry must be 1-2 sentences, got {sentence_count(ENTRY_TEXT)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
