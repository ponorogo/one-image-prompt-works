# Left Edge Cuts It in Half

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/ponorogo/one-image-prompt-works/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/ponorogo/one-image-prompt-works/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

An entry for the make.fun bounty "One Image Prompt That Always Works": a program that writes two lines to `entry.txt` — a reusable image-generation prompt of at most 140 characters, then the one concrete visual detail that prompt forces. The prompt works for any subject because it fixes only viewpoint, light, medium, and framing; the forced detail is the frame's left edge cutting one background object in half with only its right half showing, the kind of accidental crop that makes a picture feel taken rather than staged.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the two entry lines to `out/entry.txt` and prints the destination path. Without `MAKEFUN_OUTPUT_DIR`, it writes to `/output/entry.txt`.

## Requirements

Python 3, standard library only. No dependencies, no network access.

## License

MIT
