# Event Horizon Studio

The shared creative workspace for **Event Horizon**: scientific notes, Field Journal, diary,
the player's skill tree, creature skills, new materials, upgrades, lore and the idea board.

**Open it:** https://dumbdumbdogs1.github.io/event-horizon-studio/

Also on this site: [the whole game as dot points](https://dumbdumbdogs1.github.io/event-horizon-studio/overview.html), the [Room Lab](https://dumbdumbdogs1.github.io/event-horizon-studio/room_lab.html),
the [Station Bestiary](https://dumbdumbdogs1.github.io/event-horizon-studio/bestiary.html) and
[the game itself](https://dumbdumbdogs1.github.io/event-horizon-studio/game/play.html). They all save to the same place.

## How saving works (no server)
- Everything the team has saved lives in [`data/studio.json`](data/studio.json); the page loads it for everyone.
- Your edits are kept in your browser first. Press **Send to team**: a GitHub issue opens, pre-filled.
  Press **Submit** (needs a free GitHub account). A GitHub Action applies it to `data/studio.json`
  within a minute or two and closes the issue.
- Saves from the owner and collaborators apply automatically. Anyone else's save waits until the
  owner adds the **approved** label to the issue.

## Drawing
Creature skills and ideas have a **Draw in Piskel** button. [Piskel](https://github.com/piskelapp/piskel)
(Apache-2.0, see `piskel/LICENSE.txt`) is hosted in `piskel/`; drawings save into the entry (keep them small).

Generated from the game project (`tools/studio_server/build_github.py`). Don't edit `index.html` by hand.
