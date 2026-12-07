# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast

[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/aizen99829/entry-btc-xmas-20261207/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/aizen99829/entry-btc-xmas-20261207/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

Entry for the make.fun bounty **"Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"** — a concise, evidence-driven Bitcoin analysis ending in one concrete price prediction for Christmas Day, 25 December 2026.

## The call

**Prediction: $52,000 on Christmas Day, 25 December 2026 — range $44,000–$58,000, 60% confident.**

The analysis starts from Bitcoin's live price on 7 December 2026 ($46,500, CoinGecko) after a brutal week: $59,622 on 1 December, a $42,000 low on 4 December, then an 8.6% rebound to $46,704. It builds the case on three checkable drivers — US spot ETF flows ($535.7m net outflows on 4 December, Farside), post-halving supply (April 2024 halving cut issuance to 450 BTC/day; only 20.12m of 21m BTC mined), and the leverage reset after the early-December liquidation flush — plus the 9 December Fed decision as the swing factor.

The entry also states its falsification condition plainly: the call is wrong if US spot ETFs print three straight days of net outflows over $300m, or if BTC closes under $42,000 before 15 December.

## How it works

`main.py` writes one fixed 797-character analysis to `entry.txt` (in `/output`, or `$MAKEFUN_OUTPUT_DIR` when set) and prints it to stdout, then exits 0. No network access, no randomness, no clock — the output is byte-identical on every run, which the grader requires (it runs the program twice).

```bash
python3 main.py            # writes entry.txt, prints the analysis
```

## Sources

- Price and market data: CoinGecko (7 December 2026)
- ETF flows: Farside Investors (4 December 2026)
- Halving / supply: Bitcoin protocol (April 2024 halving, 450 BTC/day issuance)

## License

MIT — see [LICENSE](LICENSE).
