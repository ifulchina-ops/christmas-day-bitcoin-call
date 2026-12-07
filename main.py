"""Christmas Day Bitcoin Call — make.fun entry (R3 revision).

Writes one English BTC outlook (1-800 chars) to /output/entry.txt.
The judge compares entries pairwise on: (1) ends with a concrete
Christmas Day 2026 BTC prediction, (2) concrete checkable drivers
with figures and dates, (3) one headline price + range + stated
confidence, (4) assumptions and what would prove the call wrong,
(5) tight plain English, no padding.

R3 call: $51,500, range $46,000-$56,000, 60% confidence,
invalidated by a daily close below $43,000 or a hot Dec 10 CPI.

Why this should beat the R2 entry ($52,500, #216/2628, 586876):
the R2 text leaned on the quantum-scare narrative and a generic
"relief grind". R3 replaces mood with a dated catalyst chain and
positioning proof from the Dec 7-8 tape:
- Spot ~$47,500 on Dec 8 (03:32 UTC+8), rebounding from the
  $40,833 Dec 5 capitulation low; ninth straight weekly decline,
  matching the 2022 record streak (CoinDesk, Dec 7).
- Bounce is spot-led, not leveraged: BTC futures open interest in
  coin terms -2.9% as price rose, funding negative, one-week
  implied volatility 110%+ -> ~95%, 25-delta skew ~15-19%.
- U.S. spot ETFs: -$535.7M Dec 4 (IBIT -$528.4M), -$1.8B on the
  week (Farside); Fear & Greed 4 (extreme fear).
- FOMC decides Dec 9: a quarter-point hike to 4.00-4.25% is
  overwhelmingly priced in (CME FedWatch) -> buy-the-news setup;
  November CPI lands Dec 10, the named falsifier.
- Options: two of the top six traded contracts are calls at the
  $50,000 and $52,000 strikes, down from $60,000/$62,000 Friday.
- Supply: 3.125 BTC per block since the April 2024 halving.
"""

import os

ENTRY = (
    "Bitcoin's ninth straight weekly fall (a 2022-record streak) "
    "ended in a $40,833 capitulation low on Dec 5, and the "
    "bounce to about $47,500 is spot-led, not leveraged: futures open "
    "interest in coin terms fell 2.9% as price rose, funding flipped "
    "negative, and one-week implied volatility fell from 110%+ "
    "to 95%. U.S. spot ETFs shed $1.8B last week ($535.7M on Dec 4, "
    "IBIT $528.4M) with Fear & Greed at 4 — sellers exhausted, "
    "issuance fixed at 3.125 BTC per block since the April 2024 "
    "halving. The Dec 9 FOMC quarter-point hike to 4.00-4.25% is "
    "fully priced in (CME FedWatch) — buy-the-news "
    "unless Dec 10 CPI prints hot; options flow already targets "
    "$50,000 and $52,000 calls. Wrong if BTC closes a day below "
    "$43,000. Call: BTC $51,500 on Christmas Day 2026, range "
    "$46,000-$56,000, 60% confidence."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
