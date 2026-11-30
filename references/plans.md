# Steps 6-7: Scene plans and recording

One plan = one scene: a fresh world (flat, or real terrain), a set, a player who acts, mobs, props and effects,
recorded with Flashback; each camera is exported as an MP4 into `engine/out/<name>/` with `log.json` (where everyone
was, tick by tick, and every named moment). Full field list: `engine/README.md`. Test plans in `engine/plans/` show every feature.

## Coordinates and time
- Positions are `[x, y, z]` **relative to the stage origin** (centre of block 0,0); `y = 0` is standing on the ground,
  so `~ ~-1 ~` in a command is the block under the origin.
- Time is in **scene ticks**: 20 = 1 second, from `t = 0`.

## The parts of a plan
```json
{
  "name": "line03",
  "length": 160,
  "stage": {"type": "natural", "seed": "scene"},
  "player": {"pos": [0, 0, -4], "face": [0, 1, 0]},
  "looks": {"skin": "skins/player.png", "model": "wide"},
  "setup": ["gamerule mob_griefing false", "summon creeper ~ ~ ~4 {PersistenceRequired:1b}"],
  "events": [{"after": "creeper.swell_start", "delay": 5, "cmd": "!ring 0 0 0 3 40"}],
  "actions": [{"t": 10, "do": "walk", "to": [0, 0, -0.5], "id": "step_in"},
              {"after": "creeper.swell_start", "delay": 1, "do": "sprint", "to": [3, 0, -12]}],
  "props": [{"id": "num", "text": "3", "color": "red", "at": [0, 2.5, 4], "in": {"after": "creeper.swell_start", "anim": "pop"}}],
  "watch": ["creeper"],
  "cameras": [
    {"name": "hook", "from": 0, "to": 60, "frame": {"subjects": ["player", "creeper"], "size": "wide", "angle": [35, 60], "height": [25, 14]}},
    {"name": "face", "from": 0, "to": 50, "frame": {"subjects": ["player"], "size": "close", "angle": 0, "height": 5}}
  ]
}
```
- **stage**: superflat by default, or `"natural"` real terrain (the engine finds a flat plains spot, or give `"at"`).
  `"dimension": "nether"` or `"end"` films there: give `"at": [x, y, z]` with y under the Nether's roof, found first
  with `/locate biome` in a world with the same seed. No structures, no grass platform: the real terrain is the set.
- **slow**: `[{"from": 18, "to": 58, "rate": 4}]` records those ticks at 4 game ticks a second so a heavy burst (a
  build popping in, thousands of blocks or dozens of mobs in one tick) lands one tick per frame instead of jumping.
  The video still plays at normal speed; only the recording takes longer. Use it for every big pop-in.
- **setup**: commands run once while staging (no leading slash). Build the set; summon every mob here so nothing pops in.
- **events**: timed commands `{"t": N}` or triggered `{"after": "<event>", "delay": N}`; repeat with `"every"`/`"until"`.
  Commands starting with `!` are scene specials: crack stages, mobs walking/facing/posing/aiming/following paths, health,
  sleep, timelapse, particle rings, outlines, ghost shapes, bumps (list in `engine/README.md`).
- **actions**: the player moves like a real player (an analog stick, never teleports): `walk`, `sprint`, `stop`, `look`,
  `jump`, `sneak`, `attack`, `use`, `mine` (breaks a block the real way), `dig`, `swing`, `slot`, `gamemode`.
- **props**: items, any block with its real model, or text in the game font that pop in, drop and squash, rise, grow,
  bob, spin, tilt on a pivot, move on keyframes, pop out, or land and become the real block. Each logs `<id>.landed` etc.
- **visuals**: 44 ready-made devices: towers with counters, bar charts, balance scales, gauges, loot walls, dice,
  wheels, timers, heatmaps, chunk outlines, paths, x-ray cutaways, pours, cranes, showcases, versus arenas... One line
  each in a plan; the list is in `engine/README.md` (Visuals). They're shortcuts, not limits: pick one only when it's
  the best way to show the idea, tweak it freely, combine them, or build something new. Every number should still
  be a physical thing that moves.
- **rules**: `freezeFluids`, `deadPlayerStays`, `orbsMerge`, ... for scenes the normal game would spoil.
- **looks / people**: the user's skin, extra characters with their own skins, your own textures for any block or item.
- **watch**: entity types logged every tick, so frame cameras can follow them and the edit can find their moments.
- **cameras**: `frame` cameras (preferred), moving `keys` cameras, fixed `pos`/`look`, or `pov` (first person with the
  real HUD: hearts, XP, hotbar). `"fps": 60` for slow motion. `"export": {"shaders": true}` for a shader look.

## Rules learned from real runs
- **Trigger on events, not guessed times** (`after`), so the picture happens on cue. Every named moment is in the log.
- **Hook shot**: the subject big and already moving by 0.5 s. For a mob that must move at t = 0, use `"freeze": false`,
  speed 0 in setup and back at t = 0.
- Never put the player between the camera and what the line is about. Leave room for motion.
- Give each line's moment 2-3 cameras (wide, side, close) so the edit has choice.
- Mobs burn in daylight: record at night (`time set 18000`) and draw it as day at export (`"export": {"timeOfDay": 1000}`).
- Sleeping only works at night. Zombie loot and grass seeds fill the frame: `kill @e[type=item]` every few ticks.
- Mobs on one team with the player ignore them; use two teams with `collisionRule never` to stop pushing.
- Advancements pay XP: grant them in setup if XP matters. XP orbs only pull hard well inside 8 blocks.
- Props: things that exist when recording starts freeze in the replay, so props appear only from t = 0 on (the engine
  does this). Two subjects far apart look small in a tall frame: give each its own shot.
- Frame cameras don't see walls: on a cluttered set, pick an angle with a clear view and check the frames.

## Recording
```
python3 engine/tools/scene.py run plans/line03.json plans/line04.json
```
- Runs every plan: record, timing check (retakes if the machine was too busy), camera export, frames. A few minutes per scene.
- `--record` records only (for fact tests), `--export` re-exports the cameras from the saved replay (after changing
  cameras or `out/<name>/cameras.json`), `--keep-open` keeps the game for the next run, `stop` closes it.
- It stops by itself with a reason if anything goes wrong; read the end of `engine/run/scene-engine/game.log` for more.
- **Check the frames** (`out/<name>/frames/` and each MP4) before editing. Re-run only what's wrong.
