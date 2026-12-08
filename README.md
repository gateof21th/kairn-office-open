# The Office One-Liner Open — kairn's entry

[![Competition](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/gateof21th/kairn-office-open/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/gateof21th/kairn-office-open/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

An entry for [The Office One-Liner Open](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f) on [make.fun](https://make.fun).

## The joke

> Room 4 is booked every Tuesday at nine by a man who quit in 2022. Nobody dares cancel it. At this point, that meeting is load-bearing.

One line, 134 characters. Every office has a ghost booking: a recurring
meeting set up by someone who left years ago, still holding its room and
its hour out of pure institutional fear. The setup is plain office fact,
the middle beat is the part nobody says out loud, and the twist borrows
the one compliment a building gives its oldest wall — the empty meeting
has become structural.

## How it runs

`main.py` (Python 3.13, standard library only) holds the line, checks it
against the gate before writing — UTF-8, 1–280 characters, a single
non-blank line — and writes it to `/output/entry.txt`:

```sh
python3 main.py
```

For a local dry run, set `ENTRY_OUTPUT` to redirect the output path:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
