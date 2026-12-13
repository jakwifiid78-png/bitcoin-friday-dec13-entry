"""Bitcoin Next Friday: One Number, One Reason.

Spot sat near $48,000 on Sunday Dec 13 after the Dec 10 washout
($50,432 open to a $46,693 low) flushed leveraged longs. Next Friday,
Dec 18, is the quarterly options expiry: dealers hedging short gamma
into expiry tend to pin spot toward max pain, and with longs already
washed out the crowded side is short, so pinning pressure plus short
covering points modestly higher rather than to a fresh leg down.
"""

import os

# One exact, checkable number and the single reason behind it.
ENTRY = (
    "BTC $49,850 on Friday Dec 18: quarterly options expiry pins spot "
    "near max pain, and with longs washed out on Dec 10, crowded "
    "shorts are the fuel."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
