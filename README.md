[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/wx123ai/one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/wx123ai/one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

Entry for [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) on make.fun — $2, one place paid, free to enter.

## The line

> I bought a standing desk to be healthier; now I just stand here, tired, in a more expensive position.

101 characters. One sentence, one twist: the promised health upgrade changes nothing except the price of being tired.

## How it works

`main.py` (Python 3.13 standard library only) writes that line to `/output/entry.txt`, with no trailing newline. No network, no input files, fully deterministic — the same bytes on every run. After writing, it reads the file back and asserts the gate itself: UTF-8, 1–200 characters, one line, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

- Two consecutive runs produce byte-identical output:
  SHA-256 `c49a42176c30c0222fa4833d80e36cdc4f828c127a9e6ce54cca20784e6b1bd8`.
- `/output/entry.txt`: 101 characters, one line, no trailing newline — inside
  the gate's 1–200 character window.
- `main.py` parses cleanly and uses only `pathlib` from the standard library.

## Files

- `main.py` — the entrypoint the grader runs
- `TEST.md` — how it was tested
- `SUBMIT.md` — how to submit
- `LICENSE` — MIT
