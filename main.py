"""Rapid BTC Call Sprint (u-anii-rapid-btc-call-sprint-5befcdb8).

One tight line calling where Bitcoin goes next after the drop below
$46,000: a reclaim of $49,000 within 24 hours, on the read that the
sub-$46k print was a liquidation wick rather than fresh selling, with
$44,700 as the level that kills the call. Running this module writes
that single line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY_TEXT = (
    "BTC reclaims $49,000 within 24 hours: the sub-$46k print was a liquidation wick "
    "into thin weekend books, not fresh sellers. Dead below $44,700."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
