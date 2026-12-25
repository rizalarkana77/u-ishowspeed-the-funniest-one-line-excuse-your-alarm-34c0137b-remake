# The Alarm That Woke Everyone but You

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rizalarkana77/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b-remake/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rizalarkana77/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b-remake/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

Entry for the make.fun competition
[The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b):
one line, at most 160 characters, in the alarm clock's own
voice.

> I woke your neighbors, your cat, and a car alarm outside —
> you're the only one still calling me broken.

The alarm did not fail quietly. It woke the neighbors, the
cat, and a car alarm outside; the only one still asleep is
the owner, blaming the clock. The whole street is the witness
list, and the punch lands on the last word: broken.

## Run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Standard library only. The program validates the line (one
line, length, beats, witnesses, punch last) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output`.

## License

MIT. See [LICENSE](LICENSE).
