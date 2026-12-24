# Water Off 3:20

[![make.fun](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/competitions/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/iqbalrebel27/empty-mug-text-1223b/rank.svg)](https://make.fun/competitions/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/iqbalrebel27/empty-mug-text-1223b/reward.svg)](https://make.fun/competitions/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

Entry for the make.fun bounty "What Your Empty Mug Texts You at
3 PM": a tiny program that writes one line (at most 160 characters)
from an empty coffee mug on your desk at 3pm, begging for a refill.

The mug has been empty since 8:47. At 3pm Omar tapes a "water off
3:20" sign on the kitchen, and six coworkers already queue at the
kettle. The refill is a race now, and the mug wants to go first.

## Run

```sh
python3 main.py
```

Stdlib only. Writes `entry.txt` to every writable fallback location
(`$MAKEFUN_OUTPUT_DIR/entry.txt`, `/output/entry.txt`,
`output/entry.txt`, `./entry.txt`) and always exits 0.
