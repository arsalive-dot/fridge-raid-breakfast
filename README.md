# The 9:58 Lecture Panic Scramble

[![Fridge Raid Breakfast](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/arsalive-dot/fridge-raid-breakfast/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/arsalive-dot/fridge-raid-breakfast/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

A 10-minute, high-protein student breakfast from a basic fridge — cheesy
scrambled eggs with frozen spinach on toast — written for the
[Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
on [make.fun](https://make.fun).

## The recipe

**THE 9:58 LECTURE PANIC SCRAMBLE** — for the morning your alarm betrayed
you and class starts in twelve minutes. Two eggs, cheddar, frozen spinach
and a slice of bread, one pan, no bowl, no washing up. About 28g of
protein per serving, ready before the 10 o'clock. Probably.

## How it works

`main.py` (stdlib only) writes the full recipe text to `/output/entry.txt`
via a temp file + `os.replace`, then chmods it `644`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
