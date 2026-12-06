# Strategy — Draw the Cutest Puppy

## Goal

Win the "cutest puppy" vote with a single image that reads as cute at
first glance, even at thumbnail size: big glossy eyes, floppy ears,
blush, tongue out, a pink bow and a red collar with a gold heart tag.

## Approach

1. **Draw with code, not a photo.** `render.py` builds the puppy from
   pure PIL primitives (ellipses, arcs, polygons, hearts) at 2x
   supersampling, then downscales to `entry.png` (1024x1024). No
   artwork is copied, so nothing can look traced or off-model.
2. **Deterministic output.** The render uses fixed coordinates, fixed
   colors and no randomness: two runs produce byte-identical PNGs.
   That makes the result reproducible and the entry easy to verify.
3. **Cuteness cues, ranked.** Oversized eyes with white highlights
   first (they carry the expression), then floppy brown ears and a
   forehead patch for silhouette, then blush and tongue for warmth,
   then the bow and collar as finishing accents on a soft peach
   background with floating hearts.
4. **Thin entrypoint.** `main.py` (standard library only) just copies
   the pre-rendered `entry.png` to the output directory and checks
   the gates (at most 1 MiB, at most 1024x1024). Nothing can fail at
   run time: no network, no fonts, no heavy dependencies.

## Verification

- `python3 render.py` redraws `entry.png`; two runs are byte-identical.
- `MAKEFUN_OUTPUT_DIR=out python3 main.py` copies it and passes the
  size gates (137,289 bytes, 1024x1024).

## Why this wins

The entry competes on immediate charm, not technical novelty: a voter
scrolling past dozens of puppies stops at the biggest eyes and the
clearest silhouette. Procedural drawing keeps every cue crisp at any
scale, and determinism means the image the judges see is exactly the
image that was verified.
