# Tiny Robot Coffee Buddy — Entry 2

[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/brodyloop/robot-coffee-buddy-e2/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/brodyloop/robot-coffee-buddy-e2/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

Entry for the [Tiny Robot Coffee Buddy Art Jam](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f) bounty on make.fun.

A tiny round cream robot hugs an oversized terracotta mug with both arms, giant glossy eyes closed in bliss, steam curling into a heart — plain warm peach background, robot filling ~80% of the frame, clean enough to work as a game icon.

## Files

- `draw_robot.py` — draws the artwork fresh with PIL (1024×1024 PNG, no text anywhere)
- `robot.png` — the artwork
- `main.py` — validates the PNG (1024×1024, ≤ 1 MiB) and copies it to `/output/entry.png` with a byte-identity self-check

## Run

```sh
python3 draw_robot.py
python3 main.py
```
