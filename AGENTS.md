# Mini fridge: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the fridge.

## Files

| File | What it is |
|---|---|
| `Mini fridge.json` | The recipe: every setting, part and position. **This is the master** |
| `Mini fridge.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Mini fridge** empty is under the middle of the fridge, at floor level. The front faces -Y.
- **Collections:** `Mini fridge`. Ready-made versions are named after themselves, such as `Mini fridge open`. The empty inside is always `Mini fridge`.
- **Doors turn** with `Mini fridge, door pivot` and `Mini fridge, ice box door pivot`, also in ready-made versions. Opening is minus Z when hinged on the left, and plus Z on the right. In ready-made versions, their `motion` property gives the limits.
- **The dial turns** on X with `Mini fridge, dial pivot`, also in ready-made versions.
- **Pieces:** `Mini fridge, <part>`, such as `Mini fridge, door` and `Mini fridge, shelf 1`.

## Known traps

- **Door angles are in radians** in scripts.
- **To put something in the door,** parent it to the door's pivot.
- **At full Frost** the ice touches the drip tray.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.
- **Unused pieces are hidden, not deleted.** In `Mini fridge.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Mini fridge.json`, then follow the shared guide. Check both hinge sides, both doors from closed to fully open, all colours, all cord choices, and the smallest and largest sizes.
