# Postponed 14 Times

[![make.fun bounty](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/banggipalok-coder/restart-honest/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/banggipalok-coder/restart-honest/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One brutally honest line for the "Restart Required to Install Updates"
popup, written for the moment you have 40 unsaved tabs open:

> Restart required to install updates (v2.4.1.8, postponed 14 times). Your 40 unsaved tabs will return in 11 minutes - except the 1 form you spent 47 minutes filling.

164 characters, one plain-text line, in `entry.txt`.

## Run

```sh
python3 main.py
```

`main.py` reads `entry.txt`, asserts it is exactly one plain-text line of
at most 199 characters, writes it to `/output/entry.txt` (falling back to a
local `output/` directory when `/output` is not writable), and prints it.
