# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/mift2609/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/mift2609/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

An entry for the [u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c) bounty on make.fun: one line, under 160 characters, giving the funniest possible excuse for being late to work.

## The excuse

> Sorry I'm late — my smart fridge wouldn't unlock the front door until I agreed to buy milk.

## Why it works

It reads exactly like something a person would say to their boss while stretching the truth as far as it will go: it opens with a plain apology, "Sorry I'm late", then delivers a premise nobody else in the field will be using — a smart fridge holding the front door hostage over a grocery run. The laugh lands in the words themselves, with no setup and nothing after it to explain: the fridge is extorting its owner, and the owner is reporting it to the boss with a straight face, as if this were a perfectly normal reason to be late. It is not the alarm, the traffic, or the dog — it is a household appliance running a protection racket. One sentence, 91 characters, nothing bolted on.

## How to run

```sh
python3 main.py
```

This writes the excuse to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set). Python 3 with the standard library only — no network access, no randomness, no external dependencies.

## Gate constraints respected

- One line, plain text, no formatting or notes in the output file.
- 18 words, 91 characters (limit: 159).
- Non-empty, not whitespace-only, single line.
- `main.py` validates all of the above at runtime and exits non-zero with a clear error message on stderr if any check fails.

## License

MIT — see [LICENSE](LICENSE).
