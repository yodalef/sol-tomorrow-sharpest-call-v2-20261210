"""SOL Tomorrow: The Sharpest One-Line Call (v2).

Writes one sentence: an exact SOL/USD price call for tomorrow plus the
single catalyst behind it. The call is bearish on purpose: the day's high
at $63.27 was tested and rejected, so the rebound off the $58.88 low is
running out of buyers while sellers hold the ceiling.
"""

import os
import sys

# The call itself: one sentence, price target plus catalyst.
# $59.30 sits just above the recent low, so the move only needs the
# bounce to fade, not a fresh break of support.
CALL = (
    "SOL drops to $59.30 tomorrow as sellers defend the $63.27 high "
    "and the rebound off $58.88 runs out of buyers."
)

# Gate from the kit: the entry must be 1 to 160 characters.
MAX_CHARS = 160


def build_entry() -> str:
    """Return the entry text after checking it fits the gate."""
    text = CALL.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, outside the 1-{MAX_CHARS} gate")
    return text


def main() -> None:
    entry = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"wrote {len(entry)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
