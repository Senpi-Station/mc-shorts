# Step 5: Shot plan

## The rules that matter most
1. **The picture shows what the words say, at that moment.** Read each sentence against its shot. If the shot needs
   words the line doesn't have, drop the shot or change the line. Never show the opposite of the line to make a
   "contrast" (on "they can't hear you sneak", don't show him running).
2. **Every claim gets a visualization that SHOWS it.** Lava pools lit up, the poison made visible, the spawn rule made
   physical. A mob standing still is not a visualization. This is the most common fault, by far.
3. **Show the named action itself.** "Ghasts fire" = the mouth opens and the fireball leaves it, in frame. Show the
   throw AND the hit, the cause AND the result, with its sound.
4. **An action never appears before the line that names it.**
5. **No dead time.** Every shot starts a few frames before the first motion. Nobody stands around for 3 seconds.
   Slow motion is only for the moment of action.
6. **The logic has to hold on screen.** Viewers spot items that appear from nowhere, a gap in a "sealed" box, a mob
   popping into its start position, a character teleporting. Characters walk or are cut away from; they never jump.
   Mobs never walk through blocks. Clear stuck arrows between shots.
7. **One continuous camera per action** (throw → flight → landing → reaction), with any speed change inside that
   same angle. Not three angles on one event.

## The creative bar
- **Every line is something built, transformed or happening on camera.** Never a flyover with a number pasted on top.
  "How long is it" = a tape measure shooting out along it; "the bed dries up" = the water flipping to dirt in a wave;
  "six million blocks of water" = a giant bucket tipping into it. Ask of every line: what gets built, poured, flipped,
  stacked or broken here?
- **Make it satisfying:** counters that tick as each thing lands, a burst of the block's own particles and a short rising
  pop on every block that appears, things built under or around the character. If you can imagine it, build it.
- **Props must look real and premium.** A clock is a real clock face with moving hands, not the flat clock item. A
  seed reveal is the game's own Create New World screen typing it, not a page of text.

## Motion (measured on Shorts with millions of views)
- **Cut every 2-4 s, when the idea changes**, not on a timer. Lists are the exception: 0.6-0.8 s per item.
- **Something in frame is always moving**: a slow eased camera drift, or the action. Every move eases in and out.
- **Motivated transitions**: a whip pan (~0.1-0.15 s of motion blur) chasing something that just left the frame, a
  camera tilt that becomes the reveal, a shape that match-cuts into the real world. About 3 whip pans per Short, at
  section changes only.
- **Following a moving thing**: match its speed to hold it, move slower to let it pull away, brake to let it go.
  In a vertical frame, arcs toward or away from the lens read better than sideways travel.
- **Character small, props big**: the character at about 1/5-1/4 of frame height; the item, the build or the number
  is the big thing. Close-ups only for reactions. Exception: **the hook**, where the character or the key object is
  big on frame 0.
- **Every concept is a physical build in the world** the camera can travel along: a staircase for a doubling cost,
  a ceiling of blocks for a cap, a ring of mobs for a percentage roll, a row of items for "3 out of 4".
- **Exact rhythms**: identical events at fixed spacing, in a shape seen whole. Let the game's own timers make the
  second wave (death poofs follow kills by one second).
- **Props have weight**: arc, spin, bounce smaller, settle, THEN the label pops.
- **Counters change on the physical event** (the block lands, the number ticks), never on their own clock.
- **The world persists**: earlier builds stay in the background of later shots.
- **Time of day, particles and game effects are free graphics**: dusk to night for "this takes forever", death
  poofs, potion swirls, hearts.

## Graphics
- **Use the game's own art**: real item models, the HUD (hearts, air bubbles, XP bar), the "You Died!" screen, real
  UI sounds, the Minecraft font. These look native; generic UI looks cheap.
- **Never a graphic that repeats what the voice says** (a label reading "No teleport" while the voice says it).
  Captions already carry the words. Each graphic must show something the words can't, or make the moment spectacular.
- **Avoid**: tooltip panels, progress bars, chat text, wireframe boxes and outlines, arrow diagrams, floating equations,
  pausing the game to explain. Tell it through real gameplay, slow motion and replay angles instead.
- A graphic appears **on or just before its word**, not earlier.
- **Captions**: small, lower middle, 1-3 words at a time, Minecraft-style font, one key word coloured (red for
  danger, blue for items).
- Shaders make the cinematic moments look premium. Plain vanilla does not look cheap for normal gameplay.
  Spend the visible effort on the hook, the sets and the payoff, not everywhere: over-polish everywhere reads as fake.

## Shot plan format (`5-shots.md`)
```
| # | Words (exact) | On screen | Scene / camera | Effort |
| 1 | "<hook sentence, word for word>" | <the claim happening, big, moving by 0.5 s> | line01 / hook: frame, wide, orbit | ★ hook |
```
Then list the 2-3 ★ moments and what makes each one special. Group lines that share a place and an action into one
scene plan (step 6); a scene usually serves 1-3 lines.

## What the engine can show (so plan for it)
- Real gameplay acted from a plan: the player walks, sprints, looks, jumps, sneaks, hits, uses items, mines with real
  cracks, digs, sleeps; mobs walk to marks, face, pose, aim bows, follow paths; anything a command can do.
- Real terrain or a flat stage; your own sets from commands; time of day; shaders for cinematic shots.
- First person with the game's real HUD (hearts, XP bar and level, hotbar with durability), big enough for a phone.
- Props with weight: items and blocks that pop in, drop and squash, rise, grow, tilt and pour, land and become real
  blocks; numbers and labels in the game font.
- Slow motion (60 fps export), whip pans, the death screen, chat lines.
- The user's own skin and extra characters with their own skins; custom textures for any block or item.
Wireframe outlines, chat text and labels exist for when the user asks for them; by default follow the "Avoid" list above.
