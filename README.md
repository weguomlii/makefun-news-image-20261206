# THE WORLD — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/weguomlii/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/weguomlii/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026, entered
in the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` to `/output/entry.png`. The image itself is drawn at build time
by `generate_image.py` (Pillow, local only — Pillow is not installed in the
grader, so the graded program must not import it).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Contents

- `main.py` — the entry program (copies `entry.png` to the output dir)
- `entry.png` — the 1024×1024 front page (139,678 bytes, under the 1 MiB cap)
- `generate_image.py` — build-time renderer (Pillow; not run by the grader)
- `NEWS.md` — the 6 December 2026 stories in the image, with sources
- `LICENSE` — MIT
