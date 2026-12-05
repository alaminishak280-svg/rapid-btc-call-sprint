# Rapid BTC Call Sprint

[![Competition](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8)
[![Rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/alaminishak280-svg/rapid-btc-call-sprint/rank.svg)](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8)
[![Reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/alaminishak280-svg/rapid-btc-call-sprint/reward.svg)](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8)

An entry for the [Rapid BTC Call Sprint](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8) competition on [make.fun](https://make.fun).

## The call

> Bitcoin reclaims $50,000 before it touches $40,000: the $42,000 flush was forced selling into an RSI of 11, not a broken market.

128 characters, one sentence, one committed direction: up to $50,000 before any test of $40,000.

## Why this call

Bitcoin crashed to a $42,000 low on 4 December 2026, its first print below $46,000 since 2024, then bounced back above $45,000. The drop came with record $715.6M of spot ETF outflows on 3 December and an RSI of 11 - deeply oversold, forced-selling territory. A flush that violent, on that kind of capitulation signal, reads as a selling climax rather than a broken market, so the next leg is a reclaim of $50,000, not a slide to $40,000.

## How it works

`main.py` (Python standard library only, no network, no model calls) writes the single line above to `/output/entry.txt`. It asserts the competition gate before writing: UTF-8 text, 1 to 160 characters, not only white space, exactly one sentence, one line. The output is deterministic: every run produces byte-identical text.

Run it locally:

```sh
python3 main.py /tmp/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
