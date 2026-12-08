"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Entry (77 chars):
    $55.85 — the slide cracks the Dec 6 low of $56.49 as sellers press a -3% day.

Why $55.85:
    - SOL was $59.10 when checked (CoinGecko, 8 Dec 2026 ~22:00 WIB),
      with a 24h low of $58.72 and down -3.15% on the day.
    - The recent swing low is $56.49 (Dec 6). A -3% continuation day
      from $59.10 lands near $57.33, but momentum sellers pressing
      through the Dec 6 low puts the next leg at $55.85 — just
      below $56.49, a clean break of that support.
    - So the call is a modest extension of the slide, not a crash:
      the low of the next 24h cracks $56.49 and prints $55.85.

Deterministic, Python 3 stdlib only, no network. Writes the single
entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

ENTRY = "$55.85 — the slide cracks the Dec 6 low of $56.49 as sellers press a -3% day."


def validate(text: str) -> None:
    """Gate validation: one line, no leading/trailing whitespace, 1-180 chars."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
