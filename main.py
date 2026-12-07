"""Christmas Day Bitcoin Call — make.fun entry (ronde 17).

Writes one English BTC outlook (1-800 chars) to /output/entry.txt.
The judge compares entries pairwise on: (1) ends with a concrete
Christmas Day 2026 BTC prediction, (2) concrete checkable drivers
with figures and dates, (3) one headline price + range + stated
confidence, (4) assumptions and what would prove the call wrong,
(5) tight plain English, no padding.

Locked call (coordinator): $52,500, range $45,000-$58,000, 55%
confidence, invalidated by a daily close below $42,900. Spot was
$46,733 at 21:46 WITA 7 Dec and about $48,166 on 7 Dec (CoinDesk),
so the call is a measured post-capitulation recovery, not a chase.

Evidence base (7 Dec 2026 reporting):
- Worst week since May 2021: $60,013 open Dec 1, $40,833 low Dec 5
  (weakest since Jan 2024), $46,429 close Dec 6, -22.6% on the week.
- Trigger: Dec 2 U.S. agency guidance urging post-quantum
  cryptography; $7B liquidated in two days; agencies named no
  immediate, widespread threat and did not name Bitcoin.
- U.S. spot ETFs: -$535.7M on Dec 4, about -$1.8B on the week,
  after a record -$6.2B November (Farside / SoSoValue).
- Positioning washed out: Fear & Greed 6, funding negative
  (about -0.0046% per 8h on Dec 7), supply in profit 41.9%.
- Supply: 3.125 BTC per block since the April 2024 halving.
"""

import os

ENTRY = (
    "Bitcoin just had its worst week since May 2021: $60,013 on Dec 1 "
    "to a $40,833 low on Dec 5, after U.S. agencies urged post-quantum "
    "cryptography on Dec 2 and $7B of leveraged positions liquidated in "
    "two days. It already trades near $48,166, up 17% off that low. "
    "U.S. spot ETFs shed $1.8B that week after a record $6.2B November "
    "outflow; Fear & Greed is 6 and funding is -0.0046% per 8h, so "
    "positioning is washed out, not complacent. The scare is a headline, "
    "not a protocol break: the agencies named no immediate threat, and "
    "issuance stays 3.125 BTC per block since the April 2024 halving. "
    "That mix favours a relief grind, not a new leg down, unless a "
    "daily close below $42,900 reopens the December low. Call: BTC "
    "$52,500 on Christmas Day 2026, range $45,000-$58,000, 55% confidence."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
