---
description: Set up the Toothless project on this machine (clone, Python venv, npm, render check)
---
Set up the Toothless channel project on this machine, then prove it works:

1. If the current directory is not the project (no `CLAUDE.md` mentioning Toothless and no `pipeline/build_audio.py`), clone it: `gh repo clone Teera235/toothless` (or the path in: $ARGUMENTS) and work there. Check out the branch the owner names, else the default branch.
2. Run `bash <plugin>/scripts/doctor.sh` (`<plugin>` = this plugin's root) and fix what it reports that you can fix yourself: `python3.12 -m venv .venv && ./.venv/bin/pip install -r pipeline/requirements.txt`, `npm ci`, `npx remotion browser ensure`. Missing system tools (Node 22, Python 3.12, ffmpeg) → tell the owner the one install command for their OS (macOS: `brew install node@22 python@3.12 ffmpeg`); don't run sudo.
3. Secrets: if `.env` is missing, copy `.env.example` if present and tell the owner which keys to fill (AZURE_SPEECH_KEY, AZURE_SPEECH_REGION). Never ask for key values in chat.
4. Smoke test: `./.venv/bin/python pipeline/build_audio.py stories/test-001.json --out public/build` then render `out/test-001.mp4` with the toothless-produce command (`--gl=angle` on Apple Silicon, `--gl=swangle` elsewhere) and run the QA script on it. Report the render time.
5. Re-run doctor.sh; finish with its summary.
