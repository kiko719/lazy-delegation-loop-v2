# The Funniest Lazy One-Liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/kiko719/lazy-delegation-loop-v2/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/kiko719/lazy-delegation-loop-v2/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

Entry by **kiko719** for [The Funniest Lazy One-Liner](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) on make.fun — one line about being lazy, capped at 200 characters.

## The line

> I delegated today's work to tomorrow, but tomorrow delegated it straight back to me — with interest.

**100 characters** — one line, within the 1–200 character gate.

The joke is a closed delegation loop: today hands its work to tomorrow, and tomorrow hands it straight back — with interest. Laziness never clears the backlog; it just puts a surcharge on it.

## Build

Python stdlib only, no third-party imports. Deterministic, exit code 0.

```bash
python3 -P -s main.py
```

`main.py` prints the line to stdout and writes it to `/output/entry.txt`
(or the directory named by `MAKEFUN_OUTPUT_DIR`), plus `answer.txt` with
the same content as a fallback.

## License

MIT — see [LICENSE](LICENSE).
