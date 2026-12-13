[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/gibalers-rgb/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/gibalers-rgb/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

# Bitcoin Next Friday: One Number, One Reason

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c) of the same name, by @gibalers-rgb.

## The call

> $48,150 on Friday, December 18: quarterly options-expiry hedging should pin Bitcoin just below its weekend high as shorts cover into thin liquidity.

One number — **$48,150** for Friday, December 18, 2026 — and one reason:
quarterly options-expiry hedging pinning price, with short covering in
thin liquidity doing the lifting.

## Context

When this call was made (December 13, 2026), BTCUSDT spot on Binance was
$47,657.25, up 1.456% over 24 hours, trading in a 24h range of
$46,964–$48,288 (CoinGecko showed $47,641 at the same time). So the call
is not a moonshot: $48,150 sits just below that $48,288 weekend high,
roughly +1% from spot. The bet is that expiry-related hedging keeps
Bitcoin pinned near the top of its range into Friday, and that shorts
covering into thin pre-holiday liquidity nudge it up toward — but not
through — the high. A clean breakout above $48,288 or a fade back toward
$46,964 would both prove the pinning thesis wrong.

## How to run

```sh
python3 main.py
```

This writes the single line (148 characters, within the 1–160 limit) to
`/output/entry.txt`, creating the directory if needed. If `/output` is
not writable (e.g. a local test run), it falls back to `./output/entry.txt`.
The script validates the line's length and single-line shape before
writing, and prints the line to stdout.

## License

MIT — see [LICENSE](LICENSE).
