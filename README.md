# Cutest Puppy — drawn in code

[![make.fun](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/mehrshad22020/cutest-puppy-makefun/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/mehrshad22020/cutest-puppy-makefun/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

One cute cartoon puppy, drawn entirely with code for the
[Draw the Cutest Puppy](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
bounty on make.fun: oversized glossy eyes, floppy brown ears, a forehead
patch, blush cheeks, tongue out, a pink bow, and a red collar with a gold
heart tag — on a soft peach background with floating hearts.

## How it works

- `render.py` draws the puppy with pure PIL shapes (ellipses, arcs,
  polygons, hearts) at 2x supersampling and downscales to `entry.png`
  (1024×1024, deterministic — same bytes every run). No photo or artwork
  is copied; everything is procedural.
- `main.py` (standard library only) copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`) and checks the
  gate limits (≤ 1 MiB, ≤ 1024×1024).

## Verify

```sh
python3 render.py            # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
