# AGENTS.md: use this repo with any AI agent

This repo is a **skill**: a method plus tools for making finished Minecraft explainer Shorts.
`SKILL.md` is the method and the entry point. It was written for Claude Code, but nothing in the
workflow depends on Claude: any agent that can read files and run shell commands can follow it.

## If you are an agent reading this

1. Read `SKILL.md` first. Follow its workflow in order.
2. Before each step, read the matching reference file:
   - `references/topics.md`: step 1 (topic and format)
   - `references/script.md`: steps 2-4 (facts, script, proofread)
   - `references/shots.md`: step 5 (shot plan)
   - `references/plans.md`: steps 6-7 (scene plans, recording)
   - `references/edit.md`: step 8 (the edit)
   - `references/review.md`: step 9 (check before showing)
   - `engine/README.md`: every plan field, when you need the details
3. Do the setup and work yourself; the user wants to watch, not to debug.

## Agent compatibility

| Agent | How it finds this file |
|---|---|
| OpenCode | reads `AGENTS.md` from the project root |
| Antigravity | reads `AGENTS.md` from the project root |
| Codex / Gemini CLI / most others | `AGENTS.md` is the open convention |
| Claude Code | uses `SKILL.md` directly as a skill (`/mc-explainer`) |

If your agent doesn't read `AGENTS.md` automatically, point it at `SKILL.md`: "follow SKILL.md in
this repo". Nothing else is agent-specific.

## Setup on a new computer

```bash
python3 engine/tools/scene.py doctor        # what's missing
python3 engine/tools/scene.py setup --whisper
python3 engine/tools/scene.py doctor        # everything required must say OK
```

On Windows type `python` instead of `python3`. `setup` downloads everything it can itself:
a private Java 25, Flashback, the whisper model, numpy + Pillow in the engine's own Python env.
You only install Python 3.9+, ffmpeg, and own Minecraft Java Edition. Optional: `--shaders`.

## Before starting, ask the user three things (once)

1. A skin PNG (and slim or wide arms), or the default skin.
2. The voice: record it themselves, use ElevenLabs, or use the local TTS
   (`python3 scripts/tts.py script.txt -o voice.wav`, see below).
3. Their channel so far and any topic they already want.

## Local narration (no ElevenLabs needed)

`scripts/tts.py` makes the voice file with a local TTS model:

```bash
python3 scripts/tts.py script.txt -o voice.wav            # Piper (default, fully offline)
python3 scripts/tts.py script.txt -o voice.wav --engine kokoro   # if kokoro is installed
```

Then use `voice.wav` as `"voice"` in `edit.json`. Piper voices download once into `models/piper/`.

## Ground rules (same as SKILL.md)

- No made-up facts: every number in the script is proved in the game first.
- Never promise views or money; never copy another creator's video, set, or voice.
- Experimental engine features are marked in `engine/README.md`: check their frames closely.
- Never leave the game running when you're done (`scene.py stop`).
