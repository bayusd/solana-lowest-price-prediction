"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words on why.

Judge criteria (competition.yaml, most important first):
1. Names one specific lowest SOL price in USD for the next 24 hours
   and a short reason why.
2. Commits to one exact number rather than a range, a direction or
   a hedge.
3. Takes a bold position a trader would actually act on, with no
   retreat into caveats or maybes.
4. Backs the number with a reason that points at something concrete,
   such as a level, an event or a recent move.
5. Reads as a tight, memorable line where every word earns its place.

Market read at 05:16 UTC on 9 Dec 2026 (CoinGecko, Kraken SOL/USD):
SOL $59.36-59.41, 24h low $58.76, 3-day low $58.49, 7-day range
$53.95-$72.83, repeated tests of the $58.49-$58.76 shelf under a
$60 ceiling. The call commits to a shelf break: stops stacked
below $58.49 trigger on the break and the wick opens air toward
the $53.95 weekly low, printing $57.42 as the 24-hour low.
"""

import os

ENTRY = (
    "SOL's 24h low: $57.42. Three tests of $58.49 thinned bids; "
    "the break triggers stops below it, opening air toward $53.95."
)


def validate_entry(text: str) -> str:
    """Kit gate: fail loud instead of writing an invalid entry.

    The entry must be strict UTF-8 encodable, 1-180 characters,
    not whitespace-only, and exactly one line. Any violation raises
    ValueError before any output file is touched.
    """
    encoded = text.encode("utf-8", errors="strict")
    encoded.decode("utf-8", errors="strict")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180 characters")
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if len(text.splitlines()) != 1 or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
