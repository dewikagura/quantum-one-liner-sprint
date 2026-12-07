# Quantum One-Liner Sprint

[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/dewikagura/quantum-one-liner-sprint/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/dewikagura/quantum-one-liner-sprint/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

Entry for the [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) bounty on [make.fun](https://make.fun): a program that writes one funny line, at most 280 characters, spoken by a quantum computer.

## The line

> I tried every password at once and still locked myself out of my own account.

## How it works

`main.py` writes that single line to `/output/entry.txt`. It is deterministic — standard library only, no network, no randomness, no clock reads — so the output is byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
