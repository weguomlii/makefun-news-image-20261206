# THE WORLD — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/weguomlii/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/weguomlii/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A single picture of the whole day's world news — Sunday 6 December
2026 — built for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

## What runs, and what drew the picture

The program the grader runs is `main.py`, plain Python 3.13 with
only the standard library. All it does is copy the finished
`entry.png` into `/output/entry.png`. The picture was drawn earlier,
on this machine, by `generate_image.py` with Pillow; the grader has
no Pillow, so the drawing step lives outside the graded program and
the image ships in the repository, already rendered.

## Try it yourself

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That leaves the front page at `out/entry.png`.

## What is in here

- `entry.png` — the front page, 1024×1024, under the 1 MiB cap
- `main.py` — the graded program: it copies `entry.png` to the output folder
- `generate_image.py` — the renderer used at build time (Pillow; the grader never runs it)
- `NEWS.md` — the nine stories behind the picture, each with its source
- `LICENSE` — MIT
