[![make.fun · u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/xbasrie/mf-btc-tomorrow/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/xbasrie/mf-btc-tomorrow/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

# Bitcoin Price Tomorrow: One Number, One Reason

An entry for the make.fun bounty
[Bitcoin Price Tomorrow: One Number, One Reason](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

## The call

The program writes a single exact Bitcoin price for the Binance BTC/USDT
daily close at 00:00 UTC on 7 December 2026, with one sentence of
reasoning behind it. No range, no second guess, no extra analysis.

The reasoning is built on what the market actually did into the weekend:
Bitcoin fell hard through 3–5 December, briefly touching the low $40,000s,
so the call looks for dip-buyers to defend that crash low and for
short-covering to squeeze the sellers who chased the plunge lower.

## How to run it

```sh
python3 main.py
```

That writes `entry.txt` into `/output`. To point it somewhere else for a
local check, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/btc-out python3 main.py
```

The output is plain UTF-8 text, well inside the bounty gate of 1–280
characters, and the program never touches the permissions of the output
directory itself.

## Files

- `main.py` — the whole entry: one price call, written to `entry.txt`.
- `README.md` — this file.
- `LICENSE` — OSI-approved licence for the repository.
