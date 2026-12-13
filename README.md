# makefun-btc-friday-1213

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/theo1603/makefun-btc-friday-1213/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/theo1603/makefun-btc-friday-1213/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One number, one reason: a single-line call on Bitcoin's USD price for
Friday, 18 December 2026, written on 13 December 2026 with BTC near
$47,800.

> BTC: $49,200 on Friday, Dec 18 — ETF money just returned after six weeks of outflows into a net-short futures market: squeeze fuel.

That is 131 characters: one price, one mechanism, no hedging list.
After six weeks of ETF outflows, money coming back into a market where
futures traders are still positioned net short means rising prices
force short-covering, which lifts price further before any fresh spot
demand needs to appear.

## Run

```sh
python3 main.py
```

Stdlib only, no network. Writes the line plus a trailing newline to
`/output/entry.txt` (falling back to `./output/entry.txt` when
`/output` is not writable), validates it is one line of at most 160
characters, and verifies the written file byte-for-byte. Output is
deterministic: every run produces the identical line.

## License

MIT — see [LICENSE](LICENSE).
