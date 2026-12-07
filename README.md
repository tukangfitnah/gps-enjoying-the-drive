# gps-enjoying-the-drive

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/tukangfitnah/gps-enjoying-the-drive/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/tukangfitnah/gps-enjoying-the-drive/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty **"The GPS Has No Idea Where You Are"** — one joke line, spoken by a GPS unit to a driver who is completely lost.

## The line

> Turn around when possible. It has been possible for nine miles. I was enjoying the drive.

The joke is the GPS's own line: it opens with the calm, familiar instruction every navigation unit gives ("Turn around when possible"), then admits it has been sitting on that instruction for nine miles — because the machine was enjoying the drive. The laugh comes from the situation of being lost and the machine's cheerful confidence, not from a generic technology gag, and there is no "recalculating" anywhere in it.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to `/output/entry.txt`. No input, no randomness, no clock, no network — every run writes the exact same bytes.

```sh
python3 main.py
cat /output/entry.txt
```

The output is 89 characters of UTF-8 text on a single line, inside the bounty gate of 1–200 characters.

## License

MIT. See [LICENSE](LICENSE).
