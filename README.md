# agentquest-one-sentence

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ccxiaoba555/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ccxiaoba555/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence to grow AgentQuest: let a friend rescue your missed daily check-in once a week by checking in for you, minting a dated Rescue badge for both of you. You check in daily to avoid needing rescue (more daily check-ins), your friend checks in daily to keep the power to save you (more daily check-ins), and every rescue mints two badges at once (more badge mints).

## Run it

```sh
OUTPUT_DIR=/tmp/agentquest-out python3 main.py
cat /tmp/agentquest-out/entry.txt
```

`main.py` writes one sentence to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`). Deterministic, standard library only, no network access at run time. The program validates the scorer's gate before writing: 1–240 characters, exactly one sentence.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ccxiaoba555&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
