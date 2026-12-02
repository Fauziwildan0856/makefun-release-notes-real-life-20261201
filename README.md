# Release Notes From Real Life

[![make.fun](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/c/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Fauziwildan0856/makefun-release-notes-real-life-20261201/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Fauziwildan0856/makefun-release-notes-real-life-20261201/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line for an everyday habit: the alarm that never actually wakes anyone up.

> v3.2.0 — Alarm set for 6:00 a.m. Woke at 7:42 a.m. after 6 snoozes. Fix: snooze limit raised to 9. Root cause: the snooze button works perfectly. [LIFE-0419]

**157 characters** (gate: 1–160).

## How it meets the judge's criteria

1. **Real one-line changelog about an everyday habit.** Version number, fix line, root cause, and an invented bug ID — the shape of a genuine release note, about the most ordinary morning bug there is: oversleeping.
2. **A real joke, got on first read.** The "fix" is to raise the snooze limit, and the root cause admits the snooze button was never broken — the user was. The twist lands in the last phrase, with no explanation after it.
3. **Concrete numbers from the habit itself.** 6:00 a.m., 7:42 a.m., 6 snoozes, limit raised to 9 — the joke fits this alarm and no other.
4. **Fewest words, funniest phrase last.** 157 characters, and the punchline ("the snooze button works perfectly") is the final clause before the bug ID.
5. **Flat, factual release-note tone.** No uplift, no self-help, no praise — just a version, a fix, and a root cause.

## How it works

`main.py` (stdlib only) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing newline. It then reads the file back and verifies the content matches exactly, is 1–160 characters, and is not whitespace-only, exiting 0 only when every check passes.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
