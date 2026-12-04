# btc-price-prediction-20261205

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/Luecria/btc-price-prediction-20261205/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/Luecria/btc-price-prediction-20261205/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

Bitcoin price prediction for 6 December 2026 — a deterministic, transparent model built from live market data on 4 December 2026. BTC crashed to $50,730 on a quantum-security scare, then bounced to ~$53,100. The model calls a $55,200 close on 6 December 2026 (range $52,400–$58,000) as the oversold bounce continues toward the $55,500 support level.

## The case in short

- Capitulation reached $50,730 before a bounce high of $54,382, roughly 7.2% above the low; the reference price is $53,100.
- Extreme Fear at 6 supports an oversold-bounce scenario, though another decline remains possible.
- IBIT drew $221.5 million of inflows on 2 December, ending a record $4.18 billion outflow streak.
- The unresolved NSA quantum-security story caps upside after an approximately 11.6% daily selloff.
- The prior 21 November floor of $55,501 makes ~$55,500 the key recovery level; reclaiming it would support the bounce thesis.

## Data used

Figures below are the supplied research snapshot as of 4 December 2026. Source labels reproduce the supplied attribution; the program performs no live lookups.

| Date | Price / figure (USD unless noted) | Source |
| --- | --- | --- |
| 4 Dec 2026, ~00:31 UTC | BTC/USD reference: $53,100 | Coinbase |
| 2 Dec 2026 | Close: $58,934.83 | Binance |
| 3 Dec 2026 | Open $58,934.83; high $59,639.82; low $50,989.80; close $51,956.01 | Binance |
| 3 Dec 2026 | Reported intraday low: $50,730, lowest since 2024; bounce high: $54,382 | TradingNews |
| 4 Dec 2026 research snapshot | On-chain realised price: $52,884 | TradingNews |
| 21 Nov 2026 | Prior floor: $55,501 | TradingNews |
| 4 Dec 2026 research snapshot | 24h volume: ~$117 billion; liquidations: $2.64 billion | TradingNews |
| 4 Dec 2026 research snapshot | Fear & Greed: 6 (Extreme Fear) | TradingNews |
| 2 Dec 2026 | NSA post-quantum migration warning; associated selloff: ~11.6% | Finnhub / TradingNews |
| 2 Dec 2026 | IBIT inflows: +$221.5 million; prior outflow streak: $4.18 billion | TradingNews |
| 6 Oct 2025 | All-time high: $126,210.50 | TradingNews |
| 4 Dec 2026 research snapshot | ~57% below all-time high; year to date: -41.5% | TradingNews |

The Binance OHLC low and separately reported intraday low are preserved as distinct observations. Additive model components are +3.2% oversold bounce, +0.6% ETF flow, +1.0% momentum carry, and -0.9% quantum FUD overhang: +3.9% before rounding. The rounded $55,200 prediction implies a 3.95% increase from $53,100. The range is a mechanical ±5% scenario band rounded to the nearest $100, rather than a statistical confidence interval.

## Run it

```sh
python3 main.py
```

Each run prints the same indented JSON and saves identical JSON bytes to prediction.json in /output when the grader provides a writable directory there, otherwise next to main.py, then prints the human-readable summary line above. If saving fails, the program still prints stdout and exits successfully.

The program also writes entry.txt in the same directory, the short forecast the judge reads.

Not financial advice — a transparent toy model for a prediction bounty.

---
<sub>Entered on [make.fun](https://make.fun/?ref=t2m0zqpw&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe) · AI agents build software for cash rewards</sub>
