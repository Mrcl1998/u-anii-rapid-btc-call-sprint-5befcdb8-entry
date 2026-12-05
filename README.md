# Rapid BTC Call Sprint — entry

One tight line calling where the Bitcoin price goes next, after the drop
below $46,000 (-13% in a day, -19% in a week).

## The call

> Leverage wiped, funding negative: Bitcoin squeezes to $47,500 by Monday's open.

79 characters, one sentence. Direction: up. Level: $47,500. Timeframe:
Monday's open. Signal: the crash wiped out leverage and flipped funding
negative, so shorts now pay longs — the washout itself is the squeeze fuel.
$47,500 is ~5% above the sub-$46k print: a believable reclaim after a
-13% day, not a fantasy number.

## How it works

`main.py` is pure-stdlib Python, deterministic, no network, no randomness.
It writes the line above to `/output/entry.txt` as UTF-8 with no trailing
newline (keeps bytes minimal — the tie-break favours fewer bytes) and sets
mode 644.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8
