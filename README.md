# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![Rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rsronihasan5/u-bryanphan-restart-required-to-update-the-honest-one-38780de7-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![Reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rsronihasan5/u-bryanphan-restart-required-to-update-the-honest-one-38780de7-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A stdlib-only Python program that writes one single-line popup message
(at most 199 characters) to `/output/entry.txt`, for the
[Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
bounty on make.fun.

## The popup

> Restart required. We've scheduled it for the exact second you press Ctrl+S. Your unsaved code, your 12 open tabs, and your Friday deploy are ours now.

150 characters, one line, no trailing newline.

## Run

```sh
python3 main.py   # writes /output/entry.txt (override with OUTPUT_DIR)
```

Deterministic: the same line every run. No network, no dependencies, no
secrets. The program validates the line against the gate (1–199
characters, single line, non-blank) before writing, re-reads and
re-validates the file after writing, and cleans only the contents of the
output directory — never the directory itself.

## License

MIT — see `LICENSE`.
