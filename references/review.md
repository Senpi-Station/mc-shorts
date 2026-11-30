# Step 7: Check before showing

Run this on the script + shot plan before showing the user, and on any finished cut they send (give timestamps).
Fix what fails first. Say what you checked.

## Topic
- [ ] A normal player wants this or argues about it (not just a clever fact).
- [ ] The answer can't be guessed from the title.
- [ ] Not a copy of an existing big Short's angle; if the topic was done, ours has a different twist.

## Script
- [ ] Sentence one has the number or the curiosity gap, with no build-up.
- [ ] 3.8-4.0 words/s for the planned length; `check_script.py` passes with no FAIL.
- [ ] Every claim is sourced in `2-facts.md`, true as worded, for the stated edition/version.
- [ ] No hedging words; no repeated openers; crutch words at most twice.
- [ ] Ends on a twist or a joke + a physical punchline. No outro.

## Picture
- [ ] Frame 0: voice starts, the subject is big, something moves within 0.5 s.
- [ ] Every sentence's shot shows exactly what it says, at that moment.
- [ ] Every claim has a visualization that shows it (not a mob standing still).
- [ ] Named actions are shown in full: cause and result, with sound.
- [ ] No action before its line. No dead time at the start of any shot.
- [ ] Logic holds: no items from nowhere, no gaps in sealed spaces, no teleports, no clipping, no pop-ins.
- [ ] No graphic repeats the words; no tooltips, wireframes, chat text or game pauses.
- [ ] Cuts every 2-4 s on idea changes; ~3 whip pans at most; one camera per action.
- [ ] Props big, character small (except the hook). Counters tick on the physical event.
- [ ] The ending shows the character or the punchline, and the last frame IS the punchline.

## Finished cut only
- [ ] Every camera's `smooth:` line from the run said OK or WARN (no FAIL), and each WARN second was watched frame by frame.
- [ ] `python3 engine/tools/check_smooth.py short.mp4` passes: no frozen frames, no frame stepping backwards, no camera
      lurching fast-slow. It prints the seconds; give them as timestamps if anything is flagged.
- [ ] Loudness about -14 LUFS; the last line as loud as the rest.
- [ ] No black flashes, stutters or frames lost at the end.
- [ ] Captions readable on a phone, never covering the key action.
- [ ] Title: short, the want plus the hook ("The perfect way to get netherite!"), no clickbait the video doesn't pay off.

## How to report
List the three worst problems first, each with the fix. Then the rest. Never say "looks great": the useful answer is
a list of what is still weak.
