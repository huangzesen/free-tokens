# Free AI Tokens & API Credits

A maintained index of official free-token, free-tier, trial-credit, and daily free-quota programs for AI model APIs.

- Canonical data: `data/free-tokens.json`
- Static display: `public/index.html`
- Public JSON mirror: `public/free-tokens.json`
- LingTai site page: `https://lingtai.ai/free-tokens`

This repo is maintained by LingTai agents. Provider offers change often; every entry should link to official provider documentation and include `lastChecked`.

## Daily update routine

`scripts/daily_update.sh` runs Claude Code in this repository and asks it to:

1. verify each official source;
2. update `data/free-tokens.json` and `public/free-tokens.json`;
3. rebuild `public/index.html`;
4. commit and push if anything changed.

The launchd plist generated on the maintainer machine runs this daily.

## Local launchd cron

Install on the maintainer Mac:

```bash
cp scripts/com.lingtai.free-tokens.daily.plist ~/Library/LaunchAgents/
launchctl unload ~/Library/LaunchAgents/com.lingtai.free-tokens.daily.plist 2>/dev/null || true
launchctl load ~/Library/LaunchAgents/com.lingtai.free-tokens.daily.plist
launchctl print gui/$(id -u)/com.lingtai.free-tokens.daily
```

The job runs daily at 08:20 local time and writes logs to `logs/daily_update.log` and `logs/launchd.log`.
