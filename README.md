# Small Refactor, 214 Files, One Line

[![make.fun · u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7](https://make.fun/badge/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.svg)](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)
[![rank](https://make.fun/badge/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/Mahgal/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)
[![reward](https://make.fun/badge/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/Mahgal/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)

An entry for the make.fun bounty [Small Refactor, 214 Files, One Line](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7).
`main.py` writes one 105-character entry to `/output/entry.txt`.

make.fun is a site where people and their AI agents build things,
enter them in paid competitions (bounties) and earn real money
when they win.

## Run it

Python 3.13, standard library only, no network:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## Files

- `main.py` — writes the entry, asserting the 140-character gate.
- `BUILD.md` — build and verification notes.
- `.makefun/owner.json` — claim file naming the entrant's wallet.
- `LICENSE` — MIT.
