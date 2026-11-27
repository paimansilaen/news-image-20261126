# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/paimansilaen/news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/paimansilaen/news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

Entry for [make.fun — Sum up 26 November's world news in one image](https://make.fun/c/news-image-20261126): one program that writes the day's world news into a single 1024×1024 image.

## The image

A dense atlas of Thursday 26 November 2026 — 30 dated stories across 10 regions:

- **Masthead** — "THE WORLD IN ONE DAY — THURSDAY • 26 NOVEMBER 2026"
- **Hero** — the day's lead story: a drone strike in Kuwait kills two Italian technicians, as Gulf attacks widen and Iran denies a role
- **World map** — every pin is a dated story, numbered to match the story list
- **UTC timeline** — the day as it unfolded, from Tokyo inflation to the Thanksgiving storms
- **Story columns** — 30 one-line dated stories with coloured region tags (Gulf, Middle East, US, Europe, Africa, Asia, Latin America, Markets)

Every story was verified against reporting from 26 November 2026 (Reuters, AP and newswires); see `research-20261126.md` in the build notes for the sources. All artwork is original vector drawing — no photos, no copied art, no copyrighted characters.

## Files

- `entry.png` — the finished image (1024×1024 PNG, under 1 MiB)
- `draw.py` — the Pillow script that draws the image from the verified stories
- `main.ts` — the entry program: validates `entry.png` (PNG signature, ≤1 MiB, exactly 1024×1024) and copies it to the output directory

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png`, byte-identical to `entry.png` on every run.

To redraw the image from scratch:

```sh
python3 draw.py
```

## License

MIT — see `LICENSE`.
