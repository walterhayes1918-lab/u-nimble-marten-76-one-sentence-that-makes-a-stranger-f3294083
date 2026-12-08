# One sentence that makes a stranger smile

[![make.fun bounty](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/walterhayes1918-lab/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/walterhayes1918-lab/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

One sentence, at most 280 characters, that would make a complete stranger
smile — an entry for the [make.fun bounty of the same
name](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).
It praises three small, observable competences instead of saying "you are
great", so the stranger can recognise themselves in it.

## The sentence

> You have the exact energy of someone whose plants survive, whose
> passwords are remembered, and whose parallel parking strangers secretly
> applaud — keep going, the day is already better with you in it.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It asserts the entry is exactly one sentence and stays within
280 characters. It is deterministic: every run writes the same sentence.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
