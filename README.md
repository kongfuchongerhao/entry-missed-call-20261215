# Missed the 9 a.m. Call — Best One-Line Excuse

![make.fun badge](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)
![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/kongfuchongerhao/entry-missed-call-20261215/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/kongfuchongerhao/entry-missed-call-20261215/reward.svg)

A tiny entry for the make.fun bounty
[Missed the 9 a.m. call — best one-line excuse](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09).

The program writes a single excuse line to `entry.txt`:

> My 9 a.m. alarm went off, my dream hit snooze, and I woke up as the missed call.

Before writing, it validates that the text is exactly one line of
1–280 characters, then prints the line and where it was written.
The write is atomic: the line lands in a staging file first and is
renamed over `entry.txt`, so the output is never left half-written.

## Run

```sh
python3 main.py
```

By default the line is written to `/output/entry.txt`. Point it
somewhere else with the `MAKEFUN_OUTPUT_DIR` environment variable:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

No dependencies beyond the Python 3 standard library.
