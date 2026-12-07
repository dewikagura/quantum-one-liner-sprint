# Quantum One-Liner Sprint

[![make.fun bounty](https://img.shields.io/badge/make.fun-Quantum%20One--Liner%20Sprint-blue)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](main.py)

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
