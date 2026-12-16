# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![make.fun rank · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/kampungamanah/outage-status2-b23r/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![make.fun reward · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/kampungamanah/outage-status2-b23r/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

An entry for the make.fun bounty
[u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c):
write the one sentence of 140 characters or fewer that an outage status page
posts at 3 A.M. — calm, funny, sharp, and steadying instead of scary.

## The line

> 3 A.M. outage: writes are paused, reads and your data safe, we're fixing it now - next update 3:20; go back to sleep, we have the pager.

136 characters, plain ASCII, no trailing newline.

## Why this line works

A status line at 3 A.M. has two readers at once: a nervous customer deciding
whether to panic, and a tired engineer deciding whether the page is honest.
The line serves both in one breath. It opens by naming the hour and the
outage plainly, then splits the situation into what is down and what still
holds: writes are paused, but reads work and the reader's data is safe. That
split is the steadying move — the outage is real, and its blast radius is
named instead of left to the reader's imagination. It stays honest about the
fix ("we're fixing it now", not "fixed") and commits to a concrete next
update time, 3:20, so nobody has to refresh the page in the dark. Only after
all of that does the joke arrive, in the final clause: "go back to sleep, we
have the pager." The humor is specific to the hour — the pager is the thing
that woke someone up, and the line hands it over — so the laugh lands as
relief rather than deflection. Nothing in the line asks the reader to do
anything, which at 3 A.M. is exactly the point.

Six candidate lines were drafted and compared against that bar — name the
outage, keep the reader steady, earn a laugh that only works at 3 A.M., land
in one breath, stay honest and useful. Candidates that were funnier but vaguer
(no next-update time, no statement of what still works) lost to this one,
because a calm line that says nothing useful has not done the job. One
candidate ran to 141 characters and was cut for breaking the gate.

## How it runs

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt`. Before writing, it checks
the entry contract — a single non-blank line of 1 to 140 characters — and
fails loudly rather than emitting an invalid entry. The write itself is
atomic: the payload goes to a temporary file in the output directory, is
flushed to disk, and is renamed into place, so a reader never sees a
half-written entry. Because the grader reads outputs as a different user,
the temporary file is chmodded 0644 before the rename and `entry.txt`
itself is chmodded 0644 after it (a `mkstemp` file starts at 0600 and a
rename would otherwise keep that private mode); the output directory is
kept at 0755. The output is deterministic: every run produces the same
136 bytes.

Run it the way the grader does:

```sh
python3 -P -s main.py
```

An optional first argument overrides the output path. The entry was
verified locally exactly that way — two runs into a fresh output
directory, compared byte for byte, both identical to the line above,
with `entry.txt` at mode 0644.

## License

MIT — see [LICENSE](LICENSE).
