#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes the recipe to /output/entry.txt.

Stdlib only. Writes via a temp file + os.replace so the output is never
left half-written, then chmods it 644.
"""

import os

ENTRY = """THE 9:58 LECTURE PANIC SCRAMBLE
For the morning your alarm betrayed you and class starts in twelve minutes.

YOU NEED: 2 eggs, 1 slice bread, 40g cheddar, 1 tbsp butter, a handful of frozen spinach, salt, pepper, and hot sauce to taste.

1. Pan on medium-high. Butter in. While it melts, crack both eggs straight into the pan - no bowl, no washing up, we are not animals, we are just late.
2. Throw the frozen spinach in beside them. It hisses, steams, and thaws in 60 seconds. Poke it with a fork until it stops looking like green ice cubes.
3. Scramble everything together, low and slow, dragging the spatula through until the eggs are just set and still glossy.
4. Kill the heat, shower the cheddar over the top, lid on for 30 seconds so it melts into orange glue.
5. Toast the bread in the same pan while you plate up - 30 seconds a side.
6. Pile the eggs on the toast, hot sauce, and eat standing up by the sink like a goblin.

~28g protein per serving. You will make the 10 o'clock. Probably."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
