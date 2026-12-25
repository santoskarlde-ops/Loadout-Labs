# Loadout Lab

A Gunsmith-style interface replacement for the TaCZ weapon refit screen. Loadout Lab provides a 3D weapon preview, attachment selection, stat comparisons, camos, stickers, saved blueprints, and recommended attachment builds.

![Minecraft](https://img.shields.io/badge/Minecraft-1.20.1-brightgreen)
![Forge](https://img.shields.io/badge/Forge-47.3.0-orange)
![Java](https://img.shields.io/badge/Java-17-blue)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

**Current version:** 1.0.42

TaCZ 1.2.0 or newer is required. Loadout Lab adds the Gunsmith Tablet item, so in multiplayer both the server and every client need the mod.

> Loadout Lab is an unofficial fan project. It is not affiliated with, endorsed by, or sponsored by Activision Publishing, Inc., TiMi Studio Group, or the TaCZ team. Call of Duty and Call of Duty: Mobile are trademarks of Activision Publishing, Inc. All other trademarks belong to their respective owners.

## Features

- **Gunsmith Tablet:** A held, craftable tablet (iron ingots around a glass pane, redstone at the bottom) that crafts from every installed gun pack's gunsmith table, with search and a ready-to-craft list. Recipes and costs are TaCZ's.
- **Kit loadouts:** Save the whole kit (hotbar, bag, off hand, armor and Curios slots), edit it, and equip it from the items you carry. Nothing is created.
- **Shared loadouts:** Share loadouts with other players in the same world.
- **Gunsmith interface:** Replaces TaCZ's refit screen with a 3D weapon preview, attachment slots, attachment picker, stats panel, and details panel. The original TaCZ screen can be restored in the config.
- **Preview before installing:** Recommended builds and blueprints are previewed first. Your actual weapon is changed only when you press **INSTALL**. Closing or cancelling the preview discards the draft.
- **Attachment management:** Shows installed and compatible attachments by slot, with attachment icons and stat comparisons.
- **Stickers:** Place and edit original sticker designs on a weapon. Stickers are saved per weapon and rendered with the weapon. They are currently local to the player.
- **Camos:** Includes generated camo patterns across multiple categories, special animated patterns, custom colours, and per-attachment camo options.
- **Camo sharing:** Players running the mod can share and view supported weapon camos when the mod is also installed on the server.
- **Recommended builds:** Includes Balanced, Best Damage, Best Range, Best Accuracy, Best Control, Best Mobility, and Best Fire Rate goals. Supports banned attachments, inventory-only recommendations, and minimum stat targets.
- **Blueprints:** Save and load up to five blueprints per gun and player.
- **Safe installation:** Attachment installation is planned before it starts. Missing attachments are reported rather than silently replaced.
- **LR Tactical support:** Provides the menu and camo support for recognized LR Tactical items.
- **Configuration:** Includes a Mods-menu config screen, UI options, camo settings, and recommendation settings.

## Requirements

| Component | Version |
| --- | --- |
| Minecraft | 1.20.1 |
| Minecraft Forge | 47.3.0 (Forge 47.x) |
| Java | 17 |
| TaCZ | 1.2.0 or newer |
| LR Tactical | Optional |
| Curios | Optional |

## Installation

1. Install Minecraft 1.20.1 with Forge 47.x.
2. Install TaCZ 1.2.0 or newer.
3. Download `Loadout-Lab-1.0.42.jar` from the [v1.0.42 release](https://github.com/santoskarlde-ops/Loadout-Labs/releases/tag/v1.0.42) after the build is complete and the release is published.
4. Place the Loadout Lab JAR in your Minecraft `mods` folder.
5. Launch the game, hold a TaCZ weapon, and use TaCZ's refit key.

In multiplayer, install Loadout Lab and TaCZ on the server as well.

## Usage

- **Open the Gunsmith screen:** Hold a TaCZ weapon and press TaCZ's refit key.
- **Preview a build:** Choose a recommended build or load a blueprint, then edit the preview as needed.
- **Apply changes:** Press **INSTALL** to apply the preview to the held weapon.
- **Cancel:** Close the screen or press Esc to discard an uninstalled preview.
- **Recommendations command:** `/gunsmith recommend <goal> [inventoryOnly]` evaluates the weapon in the main hand and prints the selected attachments, scores, evaluation count, and time. It does not install anything.

Available recommendation goals: `best_damage`, `best_range`, `best_accuracy`, `best_control`, `best_mobility`, `best_fire_rate`, and `balanced`.

## Configuration and saved data

The client config is stored at:

`config/tacz_attachment_screen_revamp-client.toml`

Blueprints and recommendation bans are stored under:

`config/tacz_attachment_screen_revamp/`

Most options are also available through the mod's Config button in the Minecraft Mods menu.

## Building from source

The [v1.0.42 GitHub Release](https://github.com/santoskarlde-ops/Loadout-Labs/releases/tag/v1.0.42) will include both the compiled mod JAR and the complete source ZIP.

To build locally:

1. Download and extract `Loadout-Lab-1.0.42-source.zip` from the release.
2. Install JDK 17.
3. Open a terminal in the extracted project directory and run:

```bash
chmod +x gradlew
./gradlew clean build --no-daemon
```

The output JAR is written to `build/libs/`. Gradle downloads the compile-time dependencies (TaCZ 1.2.0 hotfix from [Curse Maven](https://www.curseforge.com/minecraft/mc-mods/timeless-and-classics-zero/files/9623132), Curios from its own Maven); neither is bundled inside Loadout Lab. Install TaCZ separately in Minecraft.

### Development checks

The project includes standalone Java test harnesses under `devtools/`.

```bash
sh devtools/run-all.sh
TAZ_COMPILE_JAR=/path/to/tacz-forge-1.20.1-1.2.0-hotfix.jar sh devtools/compile-check.sh
```

The compile-check script needs a local TaCZ JAR path. These checks do not replace a full ForgeGradle build or in-game testing.

## Compatibility and known limitations

- TaCZ 1.2.0 or newer is required.
- TaCZ Creative Supplement is detected at runtime and can affect the recommendation inventory limit.
- LR Tactical support is optional.
- Compatibility with other TaCZ addons and weapon packs is expected where they register through TaCZ, but should be verified with the specific pack.
- Some TaCZ model and texture paths, including certain external or LOD models, may not support all camo rendering paths.
- Some attachment effects do not have stats exposed to the recommendation system and are treated as neutral.
- Camo and sticker visibility depends on the relevant rendering path and whether other players also have the mod.

Check [CHANGELOG.md](CHANGELOG.md) for version-specific changes and caveats.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for build requirements and contribution guidelines. Bug reports and pull requests are welcome:

https://github.com/santoskarlde-ops/Loadout-Labs

When contributing:

- Keep changes focused and testable.
- Read gun, attachment, and stat data from TaCZ at runtime; do not hardcode pack-specific IDs or stat values.
- Log and safely skip unexpected failures rather than crashing the game.
- Do not include assets from other games.
- Do not redistribute the TaCZ compile-time JAR in `libs/`.

## Credits

- **Author:** Rick
- **TaCZ:** Required mod and API dependency.
- **Gunsmith UI inspiration:** Call of Duty: Mobile. No assets from that game are included.

## License

Loadout Lab is licensed under the [MIT License](LICENSE). The license applies to the original project code and documentation. Third-party dependencies and any externally supplied assets remain under their own licenses.
