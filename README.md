# One Line, 2027: The Bold Bitcoin and AI Call

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/vickyair1/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/vickyair1/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

Entry for the [One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f) bounty on [make.fun](https://make.fun): one bold, checkable prediction tying Bitcoin and AI to 2027, in a single line of at most 180 characters.

## The line

> In 2027, an AI will publish a secp256k1 shortcut; Bitcoin will activate post-quantum addresses within 90 days, and BTC will still close above $300,000.

The call is a crisis-and-response forecast: AI-assisted cryptanalysis creates the threat, Bitcoin answers with a post-quantum address activation on a 90-day clock, and the price still closes the year above $300,000. It names Bitcoin, AI and 2027 together, stakes three checkable claims, and avoids the crowded “agents hold BTC / price goes up” angle.

## How it works

`main.py` writes the line to `/output/entry.txt` as UTF-8 bytes with no trailing newline. Before writing, it checks the bounty gate locally: 1–180 characters, not only whitespace, and exactly one line. After writing, it reads the file back and fails if the bytes differ.

```sh
python3 main.py
python3 main.py --output out.txt
```
