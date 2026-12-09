"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD close call
for tomorrow (Dec 10, 2026) plus the single catalyst behind it.

Call: SOL closes at $64.30 (+2.7% from ~$62.60).
Catalyst: the priced-in 25bp Fed hike (Dec 9, 19:00 UTC) frees Chair
Kevin Warsh's pause hint, forcing shorts to cover above today's
$63.27 high, as $951M of stablecoin inflows buys spot.
Mechanism: short-covering, not fresh ETF demand (SOL spot ETFs saw
$12.22M net outflows Tuesday) — the distinctive flow is the $951M
stablecoin inflow over 24h.
"""

import os

SENTENCE = (
    "Tomorrow SOL closes at $64.30 as the priced-in 25bp Fed hike "
    "frees Warsh's pause hint, forcing shorts to cover above $63.27 "
    "as $951M of stablecoins buys spot."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-160 UTF-8 chars.
    assert 1 <= len(SENTENCE) <= 160, f"sentence is {len(SENTENCE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
