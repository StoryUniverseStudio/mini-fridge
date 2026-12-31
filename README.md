# Mini fridge

An adjustable mini-fridge for Blender, of the kind found in college rooms, with doors that open, an ice box that frosts up, and a full back.

![A black mini-fridge with its door open, showing the shelves, the ice box and the door racks](images/preview.jpg)

- **Both doors open:** the big one, and the little one on the ice box
- **Adjustable:** size, hinge side, colour, shelves, can dispenser, frost, cord and wear
- **Complete from behind:** compressor, coil, pipes and power cord
- **Every piece is separate:** cabinet, doors, seal, shelves, drip tray, cold control, hinges, feet, compressor, coil and cord
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/mini-fridge
python3 asset-format/asset_tool.py fetch mini-fridge
```

Then link or append the **Mini fridge** collection from `Mini fridge.blend`. It has no scripts inside.

It's 47 cm wide, 50 cm deep and 64 cm high (18⅝ × 19⅝ × 25¼ in). Move or turn it with the **Mini fridge** empty, which is at floor level. Made and tested in Blender 5.3. Older versions haven't been tested.

![White, silver, black, woodgrain and cube fridges](images/kinds.jpg)

![The silver fridge, closed](images/closed.jpg)

## Changing it

Open `Mini fridge.blend`, select the **Mini fridge** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Width, Depth, Height | The size | 0.42 to 0.60 m, 0.47 to 0.65 m, 0.49 to 0.90 m |
| Hinge side | Which side the doors are hinged on | 0 left, 1 right |
| Door open | How far | 0 to 150° |
| Ice box door open | Only when the big door is open far enough | 0 to 80° |
| Can dispenser | A slot for cans in the door. Without it, the door has wide racks | 0 off, 1 on |
| Shelves | How many | 0 to 2 |
| Shelf 1 position, Shelf 2 position | Which ledge, counted from the bottom | 1 to 9 |
| Coil on the back | Off has a flat back | 0 off, 1 on |
| Power cord | Plugged in goes to a wall socket | 0 none, 1 on the floor, 2 plugged in |
| Cord reach | Sideways to the plug | 0.25 to 1.5 m |
| Wall | From the back of the cabinet to the wall | 0.07 to 0.60 m |
| Socket height | Above the floor | 0.20 to 1.2 m |
| Frost | On the ice box | 0 to 1 |
| Cold control | Where the dial is turned to | 0 to 1 |
| Colour | The case and door | 0 black, 1 white, 2 black with a silver door, 3 brown with a woodgrain door |
| Wear | Knocks and rubbed edges | 0 to 1 |

- **The number of ledges** depends on the height, and shelves stop at the highest one.
- **The wall socket isn't included.** Socket height is where the plug ends up.

![The ice box, shelves and cold control](images/inside.jpg)

![The coil and compressor on the back](images/back.jpg)

![Close-up of the compressor](images/close-up.jpg)

## Where the design comes from

It's a common type of American mini-fridge from the 2000s. The outside sizes follow listings for a [2.5 cubic foot fridge](https://www.newegg.com/sanyo-sr2570k-mid-size-refrigerator-with-platinum-door/p/N82E16896146009) and a [1.7 cubic foot cube](https://www.abt.com/Avanti-Compact-1.7-Cu-Ft-White-Refrigerator-RM1720W/p/47203.html). The walls, inside sizes, compressor, coil, cord and plug are estimates, and it isn't a copy of any maker's fridge.

## What it's made from

| Part | Repository |
|---|---|
| Cabinet, doors, ice box, drip tray and cold control | [Fridge body](https://github.com/StoryUniverseStudio/fridge-body) |
| Shelves and coil | [Wire shelf](https://github.com/StoryUniverseStudio/wire-shelf) |
| Seal | [Door seal](https://github.com/StoryUniverseStudio/door-seal) |
| Compressor | [Compressor](https://github.com/StoryUniverseStudio/compressor) |
| Cord | [Power cord](https://github.com/StoryUniverseStudio/power-cord) |
| Hinge plates and the compressor's plate | [Metal sheet](https://github.com/StoryUniverseStudio/metal-sheet) |
| Feet, screws, hinge pin, coil holders and cord collar | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Ends of the coil | [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) |
| Coating on the cabinet, door, shelves and coil | [Powder coat](https://github.com/StoryUniverseStudio/powder-coat) |
| Woodgrain door | [Laminate](https://github.com/StoryUniverseStudio/laminate) |
| Lining, trim, seal, feet and cord | [Plastic](https://github.com/StoryUniverseStudio/plastic) |
| Frost | [Frost](https://github.com/StoryUniverseStudio/frost) |
| Hinges, pipes, ice box and plug pins | [Zinc-plated steel](https://github.com/StoryUniverseStudio/zinc-plated-steel) |

## Rebuilding it

You only need this if you change the design. The fridge is described in one file, `Mini fridge.json`, which lists its settings, its parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch mini-fridge --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "mini-fridge/Mini fridge.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Mini fridge open:Standard"`, or leave out `--make` to build everything.

| Fridge | What's different | Faces: Hero, Standard, Background |
|---|---|---|
| Mini fridge | Black, closed | 395,000, 44,000, 4,000 |
| Mini fridge open | Both doors open | 395,000, 44,000, 4,000 |
| Mini fridge white | Hinged on the right, plain door racks | 393,000, 44,000, 4,000 |
| Mini fridge silver | Black with a silver door | 395,000, 44,000, 4,000 |
| Mini fridge woodgrain | Brown with a woodgrain door, more worn | 395,000, 44,000, 4,000 |
| Mini fridge cube | Smaller, with one shelf and a flat back | 334,000, 37,000, 2,500 |

The cube is 44 × 48 × 50 cm (17½ × 19 × 19½ in). The others are all the standard size.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.4.0/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

[Dorm desk](https://github.com/StoryUniverseStudio/dorm-desk), [Dorm bed](https://github.com/StoryUniverseStudio/dorm-bed) and [Dorm wardrobe](https://github.com/StoryUniverseStudio/dorm-wardrobe) are made to go with it.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.2.0:** the dial can now turn in ready-made versions. In the adjustable file, it looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Mini fridge.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The adjustable fridge looks and works the same. The old files and scripts are in version 1.1.0
- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
