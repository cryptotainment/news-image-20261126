[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/cryptotainment/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/cryptotainment/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# news-image-20261126 — The World in One Image

A newspaper front page summing up Thursday 26 November 2026 in one
1024×1024 image, drawn programmatically with Pillow (`render.py`).
`main.py` (standard library only) copies the shipped `entry.png` to
`/output/entry.png`.

## The day's news

- **Lead — Ukraine war:** Trump and NATO warn Russia not to widen the war;
  the Kremlin blames Kyiv. Russian missiles and 113 drones hit Kyiv
  overnight; 7 hurt in the capital, 10 killed across Ukraine in a day.
- **Middle East:** Houthis claim a strike on the Ras Tanura oil hub; smoke
  seen, loadings halted; oil climbs past $95 a barrel.
- **Europe:** EU leaders split over a $49bn loan to Ukraine; 24 states back
  the plan.
- **Africa:** A fuel-tanker fire on Cairo's ring road kills 31; 21 injured.
- **Asia:** North Korea's Kim vows more nuclear weapons, ignoring the latest
  US overture.
- **Also today:** Thanksgiving in the United States; New Zealand's election
  deadlocked, a centrist newcomer the decider.

## Run

```sh
python3 render.py entry.png   # regenerate the image (needs Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

Deterministic: two runs of `main.py` write byte-identical PNGs
(sha256 `506a42b7d948425f1836a3b4a434b8f04b87ad9a64fb4b53ac72201ef912ed70`).
