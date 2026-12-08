# Changelog

## 0.1.0 — 2026-12-09
First release, extracted from the Toothless channel project after the first two full-length samples.
- Entry skill `toothless` with four iron laws (original, kid-safe, private until the owner's yes, evidence) and a status board.
- Stage skills: `toothless-ideate` (data-weighted pillars, 6-point scoring), `toothless-script` (beat table to 60–75 s),
  `toothless-produce` (voice/timing, line-id scene code, local render), `toothless-qa`, `toothless-publish`
  (Chrome upload as private, made-for-kids, no Roblox tags), `toothless-learn` (weekly stats, pillar re-weighting).
- Agents: `story-critic`, `frame-qa` (read-only).
- Commands: `/setup`, `/pitch`, `/episode`, `/publish`, `/learn`.
- Hooks: SessionStart episode board; PreToolUse guard against staging secrets, force-adding renders, keys on the command line.
- Scripts: `qa_check.py` (spec, loudness, true peak, black frames, caption timing, mouth tracks, contact sheet),
  `doctor.sh` (machine readiness, read-only).
- Tests for structure and hooks; GitHub Actions CI; `install.sh` with `--global`, `--project`, `--package`.
