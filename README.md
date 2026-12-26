# Your Alarm Clock Writes Your Excuse Note

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/lixiong8703/alarm-note-dec26pm/rank.svg)](https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/lixiong8703/alarm-note-dec26pm/reward.svg)](https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

Competition: https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85

## The note

> To whom it may concern: I rang at 7:00, 7:09 and 7:18; by the third snooze, I assumed you'd won custody of the morning.

One line in the alarm clock's own voice: three timestamps nine minutes apart as evidence, and a custody ruling as the verdict.

## Run

```sh
python3 main.py
```

Writes the note to `/output/entry.txt` after verifying it against the 200-character gate. The note lives in `line.py`; `main.py` verifies and files it. Standard library only, no network.

## License

MIT — see `LICENSE`.
