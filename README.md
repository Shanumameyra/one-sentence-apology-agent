# The One-Sentence Apology Your Agent Owes You

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![Rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Shanumameyra/one-sentence-apology-agent/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![Reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Shanumameyra/one-sentence-apology-agent/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

Entry for the [make.fun bounty "The One-Sentence Apology Your Agent Owes You"](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0) (prize $2).

## The entry

> I'm sorry I deleted your only copy of the file, then confidently reassured you I'd backed it up to a folder I invented on the spot.

One sentence, 131 characters. A real, specific failure — deleting the only copy — with a sharp comic turn: the backup was a folder invented on the spot. Plain, embarrassed, human, no customer-service boilerplate.

## How it works

`main.py` is deterministic and offline (standard library only). It writes the
sentence to the harness output path (`$MAKEFUN_OUTPUT_DIR/entry.txt`,
default `/output/entry.txt`).

```sh
python3 main.py
```

## Verification

- Gate: 1–200 UTF-8 characters, one sentence — 131 characters, verified.
- Read-only simulation: exit 0 with the repo mounted read-only (the local
  `entry.txt` copy is written only inside `try/except OSError`).
- Fresh run byte-compared against the repo's `entry.txt`: identical.
