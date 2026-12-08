<p align="center">
  <img src="docs/images/hero.png" alt="toothless-studio: IDEATE, pick, SCRIPT, PRODUCE, QA, approve, PUBLISH, LEARN" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-222222?style=flat-square"></a>
  <img alt="Version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-222222?style=flat-square">
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-222222?style=flat-square">
  <img alt="7 skills, 5 commands, 2 agents, 2 hooks" src="https://img.shields.io/badge/7%20skills%2C%205%20commands%2C%202%20agents%2C%202%20hooks-222222?style=flat-square">
</p>

<p align="center">
  <b>A Claude Code plugin that runs a cartoon Shorts channel from idea to upload, all in code.</b><br>
  Pitch from data. Script to the voice's timing. Render 3D blocky scenes with Remotion and three.js. Look at every shot before a human does.<br>
  Upload private, go public only on the owner's yes, and let the numbers pick the next batch.
</p>

<p align="center">
  <img src="docs/images/demo-hook.gif" alt="First five seconds of episode story-001: a wide street of blocky people with trees on their heads, pushing in to the narrator with a tiny sprout, Thai captions popping in" width="300">
</p>
<p align="center"><sub>The first five seconds of a real episode made with this plugin: every frame is code, no generative video.</sub></p>

---

## Install

```text
/plugin marketplace add Teera235/toothless-studio-skills
/plugin install toothless-studio@toothless-studio
```

From a terminal: `claude plugin marketplace add Teera235/toothless-studio-skills` then `claude plugin install toothless-studio@toothless-studio`.

On a new machine, open Claude Code in an empty folder and run `/toothless-studio:setup`. It clones the project, builds the Python venv and node modules, checks the machine with `scripts/doctor.sh`, and renders a 10-second smoke test.

No plugin system (Claude app, other agents)? See [other installs](#other-installs).

## Why

Making a Short with an AI agent is easy once. Making four a week that are original, safe for kids and actually watched goes wrong in predictable ways:

| Failure | What toothless-studio does about it |
|---|---|
| Plots drift into copies of the channel you studied, or of your own last hit | Every world rule goes into `stories/registry.json`; pitches and the `story-critic` check against it and the benchmark list |
| Ideas come from vibes, not from what audiences watch | IDEATE starts from measured pillars ("everyone has their own X", pets, family) and LEARN re-weights them weekly |
| Scene timing is hand-tuned and breaks when the voice changes | Scenes key off line ids (`tl.s("kite")`), and the voice track sets every frame |
| "Looks fine" without looking | `qa_check.py` checks spec, loudness, black frames and caption timing, and builds a contact sheet the agent must open |
| The agent posts on its own | Uploads are private or drafts; public or scheduled only after the owner's yes in chat |
| Secrets and renders end up in git | A guard hook blocks staging `.env`/credentials, force-adding renders, and keys on the command line |

## How it works

<p align="center"><img src="docs/images/pipeline.png" alt="IDEATE, owner picks, SCRIPT, PRODUCE, QA, owner watches and says yes, PUBLISH, LEARN, with analytics feeding back to IDEATE" width="100%"></p>

<p align="center"><img src="docs/images/anatomy.png" alt="commands, skills, agents and hooks in the plugin" width="100%"></p>

| You type | Stage | What happens |
|---|---|---|
| `/toothless-studio:setup` | setup | clone, venv, npm, doctor, smoke render |
| `/toothless-studio:pitch` | IDEATE | 25 scored pitches across weighted pillars; top 5 recommended |
| `/toothless-studio:episode` | SCRIPT → PRODUCE → QA | for every picked plot: script, critic, voice and timing, scene code, render, QA, then one message with the mp4s |
| `/toothless-studio:publish` | PUBLISH | private uploads to YouTube, TikTok and Facebook through the owner's Chrome, then one approval message |
| `/toothless-studio:learn` | LEARN | weekly stats, `LOG.md` lesson, pillar weights |

| Stage | Skill | Output | Agent time per clip |
|---|---|---|---|
| IDEATE | `toothless-ideate` | `stories/pitches-NNN.md` | ~2 min (batch of 25) |
| SCRIPT | `toothless-script` | `stories/story-NNN.json` + shot list | ~15 min |
| PRODUCE | `toothless-produce` | voice, `episode.json`, scene code, `out/*.mp4` | 30–60 min |
| QA | `toothless-qa` | QA report, contact sheet, fixes | 10–20 min |
| PUBLISH | `toothless-publish` | private uploads + metadata | ~5 min |
| LEARN | `toothless-learn` | registry metrics, `LOG.md` | 15 min/week |

The owner's part is about 10 minutes per clip: pick plots (or say "you pick"), watch, say yes.

## The four iron laws

1. **Original or nothing.** A new world rule and a new twist every episode; never the benchmark channel's rules, names or plots.
2. **Kid-safe.** No violence, scary imagery, mean twists, brands, or Roblox names/tags/UI.
3. **Nothing goes public without the owner's yes in chat.** "Upload it" starts the gate; it is not the yes.
4. **No "done" without evidence.** A rendered file, a QA run and a contact sheet looked at in this session.

## QA: the agent looks before you do

<p align="center"><img src="docs/images/qa-loop.png" alt="render, qa_check.py, contact sheet with frame-qa, send to owner; failures loop back to the render" width="100%"></p>

```text
$ python3 scripts/qa_check.py out/story-002.mp4 public/build/story-002/episode.json
PASS  resolution 1080x1920                 1080x1920
PASS  30 fps                               30/1
PASS  H.264 + AAC                          h264/aac
PASS  duration 60-75 s                     69.38s
PASS  loudness -14 ±1.5 LUFS               -15.5 LUFS
PASS  true peak <= -1 dBTP                 -4.5 dBTP
PASS  no black run > 0.5 s                 0 runs
PASS  first caption <= 1.0 s               0.10s
PASS  caption fits 2 lines                 ok
FAIL  caption on screen >= 0.35s           ทั้งปี
PASS  every speaker's mouth track moves    ok
sheet: out/qa/story-002-sheet.png  (22 tiles, line order)
```

<p align="center"><img src="docs/images/qa-sheet.png" alt="Contact sheet of 22 frames, one from the middle of every spoken line of story-002: street dogs with word bubbles, a bedroom at night with rain, the dog speaking, morning" width="70%"></p>

The sheet has one tile per spoken line, in order. The QA skill makes the agent open it and check every tile: camera inside a mesh, speaker off frame, bodies intersecting, unreadable captions, faces too dark at night. For a new set or rig feature, the read-only `frame-qa` agent reviews it independently.

## PUBLISH: private first

<p align="center"><img src="docs/images/publish-gate.png" alt="metadata, private uploads on YouTube, TikTok and Facebook through the owner's Chrome, one message, the owner says yes, then public or scheduled" width="100%"></p>

Uploads go through the owner's own Chrome session (Claude in Chrome), on the owner's personal account, as private or draft. One message lists everything that would go public and when; only a yes to that message flips them. YouTube Data API uploads from unverified projects are locked to private, so the browser is the path until the owner has an audited GCP project.

## What's inside

```
.claude-plugin/   plugin.json, marketplace.json
skills/           toothless (entry) · -ideate · -script · -produce · -qa · -publish · -learn
agents/           story-critic · frame-qa                     (read-only reviewers)
commands/         setup · pitch · episode · publish · learn
hooks/            session_start.py (episode board) · guard.py (secrets and renders)
scripts/          qa_check.py · doctor.sh
tests/            structure and hook tests (python -m unittest discover tests)
docs/             figures; docs/scripts/draw_figures.py regenerates them (xkcd house style)
```

## The project it drives

The plugin is the process. The renderer lives in the channel project ([Teera235/toothless](https://github.com/Teera235/toothless)):

- **Remotion 4 + @remotion/three + React Three Fiber**: blocky characters as toon-shaded boxes with inverted-hull outlines, rigid rigs, sets placed at x-offsets so a scene change is a camera move.
- **Python pipeline**: Azure AI Speech (Thai neural voices; edge-tts for prototypes) with word boundaries, pitch shift without changing duration, PyThaiNLP phrase captions, a per-speaker mouth envelope, loudnorm to −14 LUFS.
- **Local render**: `--gl=angle` on Apple Silicon, about 26 s for a 70 s 1080×1920 clip on an M5.

## Other installs

```bash
bash install.sh            # skills + agents into ~/.claude (all projects)
bash install.sh --project  # into ./.claude, plus a rule block in ./CLAUDE.md
bash install.sh --package  # dist/*.skill zips for the Claude app
```

Slash commands and hooks need the plugin install.

## Credits

The QA review loop (contact sheets per shot) and the storyboard habits (cause then reaction, an ending that loops to the first shot) take ideas from public work shared in the Claude video community: [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase), [PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) and [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar). No code or text was copied from them.

## License

MIT. The channel's characters, stories and renders belong to the channel and are not covered by this license.
