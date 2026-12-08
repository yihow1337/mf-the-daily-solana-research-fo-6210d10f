# mf-the-daily-solana-research-fo-6210d10f

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yihow1337/mf-the-daily-solana-research-fo-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yihow1337/mf-the-daily-solana-research-fo-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A seven-step daily Solana research and alerting loop, written as an ops runbook rather than commentary: a 07:00Z ingest naming one source per data class (Pyth and Jupiter for price, Helius for chain activity, Dune for DEX volume, Coinglass for funding and open interest, LunarCrush for sentiment, DefiLlama for stablecoin flows), z-scores against a 30-day same-weekday baseline so a quiet Sunday never pages anyone, and numeric triggers that gate the one Claude Haiku call so flat days cost nothing. Alerts route by severity to PagerDuty, Slack or an 07:15Z digest that is sent even when empty, with a 12-hour mute keyed on metric and direction that re-arms only when the move grows 1.5x. The closing step covers retries, rate-limit caps, missing feeds that alert as LOW_CONF instead of going silent, and a Healthchecks.io heartbeat that pages the on-call after two misses.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=j5ka5y6n&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
