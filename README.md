# Event Horizon Studio

The shared creative workspace for **Event Horizon**: scientific notes, Field Journal, diary,
the player's skill tree, creature skills, new materials, upgrades, lore and the idea board.

**Open it:** https://dumbdumbdogs1.github.io/event-horizon-studio/

## How saving works (no server)
- Everything the team has saved lives in [`data/studio.json`](data/studio.json); the page loads it for everyone.
- Your edits are kept in your browser first. Press **Send to team**: a GitHub issue opens, pre-filled.
  Press **Submit** (needs a free GitHub account). A GitHub Action applies it to `data/studio.json`
  within a minute or two and closes the issue.
- Saves from the owner and collaborators apply automatically. Anyone else's save waits until the
  owner adds the **approved** label to the issue.

Generated from the game project (`tools/studio_server/build_github.py`). Don't edit `index.html` by hand.
