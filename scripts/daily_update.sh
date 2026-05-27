#!/usr/bin/env bash
set -euo pipefail
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
ROOT="/Users/huangzesen/work/GitHub/free-tokens"
LOG_DIR="$ROOT/logs"
LOCK="$ROOT/.daily-update.lock"
mkdir -p "$LOG_DIR"
exec >>"$LOG_DIR/daily_update.log" 2>&1

echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) free-tokens daily update start ==="
cd "$ROOT"

if ! command -v claude >/dev/null 2>&1; then
  echo "ERROR: claude command not found"
  exit 127
fi

# Avoid overlapping daily runs.
exec 9>"$LOCK"
if ! flock -n 9; then
  echo "Another update is already running; exiting."
  exit 0
fi

# Keep local checkout current when remote exists.
git pull --ff-only origin main || true

claude -p "You are maintaining the free-tokens repo. Update data/free-tokens.json by checking official provider sources for free AI token/API credit/free-tier offers. Keep only claims backed by official provider pages. Preserve schema fields. Update updatedAt and lastChecked. Then run python3 scripts/build_html.py. If data changes, write a concise summary to logs/last_update_summary.md. Do not add unverified marketing/blog claims. Providers to check include Gemini, OpenRouter, Groq, Cloudflare Workers AI, Cohere, Mistral, NVIDIA NIM, Alibaba Bailian, Baidu Qianfan, Volcengine Ark, ModelScope, Fireworks, Hugging Face Inference Providers, Anthropic, GitHub Models, plus any newly discovered official free-tier programs." --allowedTools Edit Write Bash Read Glob Grep WebSearch WebFetch -c || {
  echo "Claude update failed"
  exit 1
}

python3 scripts/build_html.py

if git diff --quiet -- data public README.md scripts; then
  echo "No changes."
else
  git add data public README.md scripts logs/last_update_summary.md 2>/dev/null || git add data public README.md scripts
  git commit -m "chore: refresh free token index"
  git push origin main
fi

echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) free-tokens daily update end ==="
