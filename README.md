# Text From Dad

[![Text From Dad](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/c/u-ikancesi-text-from-dad-3289d175)
[![Rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/tranquilnaturevista-code/text-from-dad/rank.svg)](https://make.fun/c/u-ikancesi-text-from-dad-3289d175)
[![Reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/tranquilnaturevista-code/text-from-dad/reward.svg)](https://make.fun/c/u-ikancesi-text-from-dad-3289d175)

Entry for the [make.fun bounty "Text From Dad"](https://make.fun/c/u-ikancesi-text-from-dad-3289d175) ($2, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt` — the
reply a dad sends back to a message from his kid:

> Sure. Also I zoomed in on that photo — gas gauge on E. E doesn't stand for Enough. Fill up before I'm driving out there with a can.

A real dad does not just read the text; he inspects it. He
zooms in on the photo, spots the gas gauge nobody asked about,
delivers the unsolicited advice, and ends with the rescue he
will absolutely perform while complaining about it. The crowded
angles — thermostat, "ask your mother", resting-my-eyes — were
avoided on purpose.

The program validates the line against the competition gate
(1–160 UTF-8 characters, single line, not blank) before writing
it, and re-reads the file afterwards to confirm what landed on
disk. No network, no dependencies, identical output every run.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py   # writes ./entry.txt instead
```

## License

MIT — see [LICENSE](LICENSE).
