# game-character-yelp-review-01

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![make.fun rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/xantuyz/game-character-yelp-review-01/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![make.fun reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/xantuyz/game-character-yelp-review-01/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp-style review written by a video game character about the
player controlling them. The program is deterministic and uses only the
Python standard library.

Run it with an output directory:

```sh
python3 main.py /output
```

It writes the single review line to `entry.txt` in that directory, with no
trailing newline. A file path may be passed instead of a directory; with no
argument it uses `MAKEFUN_OUTPUT_DIR` when set and otherwise `/output`. The
program checks that the entry stays within the 199-character limit before
writing and verifies the bytes it wrote.
