# Flour-Dusted Baker

[![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/nonicon/FlourDustedBaker/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/nonicon/FlourDustedBaker/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

One original square image for the make.fun contest "One Image: A Friendly
Robot Trying to Bake Bread": a tiny earnest kitchen robot, dusted head to
toe in flour with floury handprints on its belly and a heart light glowing
on its chest, stands on tiptoe on the kitchen counter and proudly hoists
a sourdough loaf far bigger than itself — one side ballooned and drooping
over like a melting helmet, the other sunken flat.

## How it runs

The finished artwork ships in this repository as `entry.jpg`
(1024x1024 JPEG, under the 1 MiB contest limit). The entry program
`main.py` uses only the Python standard library: it verifies the image
dimensions and size, clears the output directory's contents, and copies
the image to `entry.png` in the output directory (`$OUTPUT_DIR`, or
`/output` by default), where the contest gate reads it.

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
