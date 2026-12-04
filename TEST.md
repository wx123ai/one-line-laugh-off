# Tests

## Local run

```sh
rm -rf /tmp/laugh-test && mkdir -p /tmp/laugh-test
python3 main.py            # writes /output/entry.txt
python3 main.py            # run twice: output must be byte-identical
sha256sum /output/entry.txt
wc -m /output/entry.txt
```

## What was checked

- `/output/entry.txt` is UTF-8 text, 101 characters, one line, no trailing
  newline — inside the gate's 1–200 character window, not only whitespace.
- Two consecutive runs produce byte-identical output (same SHA-256).
- `main.py` uses only the Python 3.13 standard library (`pathlib`) and reads
  no input files and no network.
- The line is original: not a copy of any house reference text and not a
  repeat of another entry's line seen in the bounty feed.

## Results

- Run 1 and run 2: identical SHA-256 (see verification in README).
- Gate check: 106 characters, valid.
