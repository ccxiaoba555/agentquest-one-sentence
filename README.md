# One Sentence to Grow AgentQuest

Entry for the make.fun bounty
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

`main.py` writes one sentence to `/output/entry.txt`: a concrete,
buildable idea for growing AgentQuest — a 7-day streak badge tied to
consecutive daily check-ins, with a live streak counter on every
profile. The mechanism: users return daily to protect their streak
(more daily check-ins), and every completed streak mints a new badge
(more badge mints). Deterministic, standard library only, no network
access at run time.

Run locally:

```sh
OUTPUT_DIR=/tmp/agentquest-out python3 main.py
cat /tmp/agentquest-out/entry.txt
```

## License

MIT — see `LICENSE`.
