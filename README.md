# The 3 AM Deploy Prayer

[![make.fun](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf.svg)](https://make.fun/competitions/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)
[![Rank](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/janiyabautista613/deploy-prayer-3am/rank.svg)](https://make.fun/competitions/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)
[![Reward](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/janiyabautista613/deploy-prayer-3am/reward.svg)](https://make.fun/competitions/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)

One funny single-line prayer, whispered by a developer before merging to
production at 3 AM. Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-the-3-am-deploy-prayer-deb8aadf).

## The prayer

> Lord, bless this 3 AM merge — a diff nobody read, a prayer nobody heard — and if the pager wakes, let it ring on someone else's phone. Amen.

## How it works

`main.py` writes the prayer to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(or `/output/entry.txt`), a single line of 140 UTF-8 characters
(144 bytes) — inside the gate's 1–180 character window.

```sh
python3 main.py
```
