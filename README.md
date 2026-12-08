# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/vivcupu21/milo-animation-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/vivcupu21/milo-animation-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula** ($2 USDC, deadline 9 Dec 2026 12:25 WIB).

`main.py` (Python 3.13, stdlib only) writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`: a scene-locked prompt template for *Milo the Orange Cat and the Rain Lantern* — a verbatim character lock, a sound lock (rain bed + lantern hum), a fixed look, a 5-scene application from the first rainy street to the lantern's glow, and a concrete workflow with toolchain and settings a stranger can follow without asking a question.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

The output is 997 UTF-8 characters (gate: 1–1000), deterministic — the same bytes on every run.

## License

MIT — see [LICENSE](LICENSE).
