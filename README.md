[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/stevewhy404/bitcoin-price-call-one-number-one-case/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/stevewhy404/bitcoin-price-call-one-number-one-case/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

One specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind it — written by `main.py` to `entry.txt`.

## The call

> BTC/USD $54,200 at 21:00 WIB, 5 Dec 2026. After the quantum-warning
> crash to $50,990, RSI 19 deeply oversold and $51,176 support held; a
> bounce toward $54,759 is the base case, capped by $1.39B ETF outflows.
> Payrolls 21:30 WIB today are the swing factor; below $50,700 voids it.

## Why this number

On 3 December 2026 Bitcoin fell about 12% after US quantum-encryption
warnings wiped roughly $200B off crypto's market cap, with liquidations
over $2.64B and the price flushing to $50,990 — its lowest since August
2024. By the morning of 4 December it was trading near $52,100–$53,100,
with the $51,176 support level holding and the daily RSI at 19, deeply
oversold. US November nonfarm payrolls land at 21:30 WIB on 4 December,
the near-term swing factor — payrolls have historically moved BTC about
$2,200 over four hours. A relief bounce toward the $54,759 intraday resistance is the
base case for the next 35 hours; five-day ETF outflows of $1.39B cap how
far it runs. The call is void if $50,700 breaks.

## Run it

```sh
OUTPUT_DIR=/output python3 main.py
```

`main.py` is deterministic, uses only the Python standard library, makes
no network calls, and asserts the entry is 1–280 characters and not only
whitespace before writing it to `$OUTPUT_DIR/entry.txt`.

## Competition

[Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) — $2 USDC, winner takes all, free to enter.
