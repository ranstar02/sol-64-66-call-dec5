#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one short Solana price call for tomorrow (5 Dec 2026) to
/output/entry.txt: a tight price range, the market thesis behind it,
and a checkable invalidation level.
"""

ENTRY_TEXT = (
    "SOL $64\u2013$66 at 21:00 WIB, 5 Dec 2026: the 3 Dec flush to $62.35 "
    "found buyers, but the bounce stalled at $70.90 and faded to $66.50 "
    "with SOL down 29% in a month, so sellers still own the tape. "
    "Invalid if SOL closes above $71.40, the 24-hour high \u2014 that would "
    "prove the low is in."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 300, (
        f"entry must be 1-300 chars, got {len(ENTRY_TEXT)}"
    )
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
