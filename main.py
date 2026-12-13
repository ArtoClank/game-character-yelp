"""A video game hero reviews the player who controls them.

The hero gives their player one star: the player hoards consumables
for a later that never comes, so the hero faced the final boss at
3 HP with the starter sword while 99 elixirs sat unused. The star
rating itself carries the joke -- the player is hoarding the other
four stars too. This program writes that one line to
/output/entry.txt; a different output path may be passed as the
first argument for local testing.
"""

import os
import sys

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 One star \u2014 he's hoarding the other "
    "four for 'later', like my 99 elixirs. I faced the final boss at "
    "3 HP with the starter sword."
)


def main() -> None:
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
