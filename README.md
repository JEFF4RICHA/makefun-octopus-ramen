# makefun-octopus-ramen

[![make.fun · u-bryanphan-eight-arms-one-ramen-pot-918097a0](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/JEFF4RICHA/makefun-octopus-ramen/rank.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/JEFF4RICHA/makefun-octopus-ramen/reward.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)

Eight arms, one ramen pot: a coral-red octopus chef in a twisted headband
runs a tiny night ramen counter with every arm at once — noodles lifted
high, broth poured, egg cracked, scallions chopped, broth tasted with one
eye closed in bliss, the next order ticket held up, steam fanned, and a
finished bowl served to a delighted cat customer. Warm lantern light
against a deep teal kitchen.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png (1024x1024)
```

`main.py` checks the shipped `entry.jpg` against the gate caps (whole
JPEG, 1024x1024, at most 1 MiB) and copies it to `/output/entry.png`, or
to `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader. Pure Python
standard library, no dependencies.
