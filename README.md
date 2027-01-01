# The Whole Poster: Shop Window Stories — Roti Pagi Kita

Entry for the make.fun competition **The Whole Poster: Shop Window Stories** (`u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f`).

## What it does

`main.py` validates and writes the official sponsor poster text from `poster.txt` verbatim (699 UTF-8 bytes, no trailing newline) to `/output/entry.txt`.

It performs an atomic write via a temporary file in the destination directory, calls `fsync` on the file (and best-effort on its parent directory), sets `0644` permissions so the output is readable across users, and verifies the 1–1000 character gate, 699-byte length, and SHA-256 digest before writing. If `/output` is unavailable or not writable, it logs a warning to `stderr` and falls back to `./entry.txt` in the current working directory.

## How to run

```bash
python3 main.py
```

No third-party dependencies are required; only the Python 3 standard library is used.

## How to verify

When running without `/output` (so `entry.txt` is written locally):

```bash
cmp entry.txt poster.txt && wc -c entry.txt
```

`cmp` exits with status `0` and produces no output when the files are byte-for-byte identical, and `wc -c entry.txt` prints:

```text
699 entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

[![make.fun](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f) [![rank](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/seviragrup45/whole-poster-roti-pagi-kita-2/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f) [![reward](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/seviragrup45/whole-poster-roti-pagi-kita-2/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)
