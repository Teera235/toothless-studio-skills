#!/usr/bin/env bash
# Install toothless-studio without the plugin system (the plugin install in README is preferred:
# it adds slash commands, reviewer agents and hooks).
#   bash install.sh            -> skills + agents into ~/.claude (all projects)
#   bash install.sh --project  -> skills + agents into ./.claude and a rule block in ./CLAUDE.md
#   bash install.sh --package  -> dist/*.skill zips for uploading to the Claude app
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS=(toothless toothless-ideate toothless-script toothless-produce toothless-qa toothless-publish toothless-learn)
MARK="<!-- toothless-studio -->"

case "${1:-}" in
  --project) DEST="$PWD/.claude" ;;
  --package)
    mkdir -p "$ROOT/dist"
    for s in "${SKILLS[@]}"; do
      (cd "$ROOT/skills" && rm -f "$ROOT/dist/$s.skill" && zip -qr "$ROOT/dist/$s.skill" "$s")
      echo "packaged dist/$s.skill"
    done
    exit 0 ;;
  ""|--global) DEST="$HOME/.claude" ;;
  *) echo "usage: $0 [--global|--project|--package]" >&2; exit 2 ;;
esac

mkdir -p "$DEST/skills" "$DEST/agents" "$DEST/toothless-studio"
for s in "${SKILLS[@]}"; do
  rm -rf "${DEST:?}/skills/$s"
  cp -R "$ROOT/skills/$s" "$DEST/skills/$s"
  echo "installed skill $s"
done
cp "$ROOT"/agents/*.md "$DEST/agents/"
# skills refer to <plugin>/scripts; keep a copy next to them
rm -rf "$DEST/toothless-studio/scripts" && cp -R "$ROOT/scripts" "$DEST/toothless-studio/scripts"
echo "installed $(ls "$ROOT"/agents/*.md | wc -l | tr -d ' ') agents and scripts in $DEST/toothless-studio/scripts"

if [[ "${1:-}" == "--project" ]] && ! grep -qF "$MARK" CLAUDE.md 2>/dev/null; then
  cat >> CLAUDE.md <<RULES

$MARK
## Studio pipeline
All channel work goes through the \`toothless\` skill: IDEATE → SCRIPT → PRODUCE → QA → PUBLISH → LEARN,
episode state in \`stories/registry.json\`. Uploads are private until the owner says yes in chat.
QA script: \`.claude/toothless-studio/scripts/qa_check.py\`.
RULES
  echo "added the toothless-studio rule block to CLAUDE.md"
fi
echo "done. start with: use the toothless skill to <what you want>"
