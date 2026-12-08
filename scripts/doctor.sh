#!/usr/bin/env bash
# Check that this machine can run the Toothless pipeline. Read-only: installs nothing.
# usage: bash doctor.sh [project_dir]
set -uo pipefail
P="${1:-$PWD}"
ok=0; bad=0
pass() { printf '  \033[32mOK\033[0m   %s\n' "$1"; ok=$((ok+1)); }
fail() { printf '  \033[31mFAIL\033[0m %s  -> %s\n' "$1" "$2"; bad=$((bad+1)); }
warn() { printf '  \033[33mWARN\033[0m %s  -> %s\n' "$1" "$2"; }

echo "system"
v=$(node -v 2>/dev/null | sed 's/v//;s/\..*//'); [[ "${v:-0}" -ge 22 ]] && pass "node $(node -v)" || fail "node >= 22" "brew install node@22"
py=$(python3.12 --version 2>/dev/null || python3 --version 2>/dev/null); [[ -n "$py" ]] && pass "$py" || fail "python 3.12" "brew install python@3.12"
command -v ffmpeg >/dev/null && pass "ffmpeg $(ffmpeg -version | head -1 | awk '{print $3}')" || fail "ffmpeg" "brew install ffmpeg"
command -v gh >/dev/null && gh auth status >/dev/null 2>&1 && pass "gh signed in" || warn "gh" "gh auth login (needed to clone/push)"
[[ "$(uname -m)" == "arm64" && "$(uname)" == "Darwin" ]] && pass "Apple Silicon: render with --gl=angle" || warn "not Apple Silicon" "render with --gl=swangle (CPU, slower)"

echo "project: $P"
[[ -f "$P/pipeline/build_audio.py" ]] && pass "Toothless project found" || { fail "project" "gh repo clone Teera235/toothless"; echo "summary: $ok ok, $bad failed"; exit 1; }
[[ -x "$P/.venv/bin/python" ]] && pass ".venv" || fail ".venv" "python3.12 -m venv .venv && ./.venv/bin/pip install -r pipeline/requirements.txt"
[[ -x "$P/.venv/bin/python" ]] && "$P/.venv/bin/python" -c "import edge_tts, pythainlp, numpy" 2>/dev/null && pass "python deps" || fail "python deps" "./.venv/bin/pip install -r pipeline/requirements.txt"
[[ -d "$P/node_modules/remotion" ]] && pass "node_modules" || fail "node_modules" "npm ci"
if [[ -f "$P/.env" ]]; then
  grep -q '^AZURE_SPEECH_KEY=.\+' "$P/.env" && grep -q '^AZURE_SPEECH_REGION=.\+' "$P/.env" \
    && pass ".env has Azure keys (values not shown)" || warn "Azure keys" "fill AZURE_SPEECH_KEY/REGION in .env; edge-tts is prototype-only"
else
  warn ".env" "no .env: TTS falls back to edge-tts (prototype only)"
fi
git -C "$P" check-ignore -q .env 2>/dev/null && pass ".env is git-ignored" || fail ".env not ignored" "add .env to .gitignore"
[[ -f "$P/stories/registry.json" ]] && pass "episode registry" || warn "registry" "create stories/registry.json (toothless skill)"
echo "summary: $ok ok, $bad failed"
[[ $bad -eq 0 ]]
