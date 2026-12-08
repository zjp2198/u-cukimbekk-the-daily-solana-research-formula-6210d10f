"""The Daily Solana Research Formula — make.fun entry.

Writes a single practical AI workflow formula (1-600 UTF-8 chars) for
automating daily Solana market research and alerting to /output/entry.txt.

The formula is a fixed, deterministic string: no network, no clock, no
randomness, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "DAILY SOL RESEARCH LOOP, 06:00 UTC: 1) INGEST Birdeye price/volume, "
    "Helius webhooks (whale wallets, new mints), Jupiter quotes, Santiment "
    "sentiment, Dune holder dashboards to Postgres. 2) SCORE tokens: 1h "
    "momentum, volume z-score>2, holder growth>5%/day, RugCheck pass. "
    "3) FILTER: drop liquidity<$50k, 24h vol<$10k, or sentiment spike "
    "without on-chain confirm. 4) ALERT via Telegram, tiers info/watch/act; "
    "dedupe by mint+signal 6h; quiet hours 00-06 UTC except moves>20%. "
    "5) LOG every decision; nightly GPT-4o digest; retry 3x exponential "
    "backoff, cache last-good, PagerDuty after 2 missed runs."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the write round-trips byte for byte before reporting success.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("written entry does not match the formula", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
