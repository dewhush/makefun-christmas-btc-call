from pathlib import Path

TEXT = """Bitcoin trades at $47,165 on 7 December 2026, down 37.8% from $75,776 thirty days ago and up 6.95% in the last 24 hours. BTC now sits near the bottom of a 30-day range of $43,042-$75,776, after a 20.9% slide in seven days. That is capitulation and short-covering, not a new uptrend.

Supply argues for a partial recovery rather than new highs: the April 2024 halving cut issuance to 3.125 BTC per block (about 450 BTC a day, roughly $21M at this price), so sell flow into weakness is thinner. Eighteen days is too short to reclaim $75,776 but enough to repair part of the drop.

Assumes no sustained ETF outflows and no Fed surprise; it fails if BTC closes below $43,042, the 30-day low, or above $62,000 before Christmas. Christmas Day 2026: $52,000; range $44,000-$58,000; confidence 50%.
"""

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
