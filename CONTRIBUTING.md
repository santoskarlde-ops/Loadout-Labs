# Contributing to Loadout Lab

Contributions, bug reports and compatibility reports are welcome.

## Before opening a pull request
- Keep changes focused and explain the user-visible problem they solve.
- Build with JDK 17 and Minecraft Forge 1.20.1 / Forge 47.x.
- Run the standalone checks with `sh devtools/run-all.sh`.
- Run `./gradlew clean build --no-daemon` when a full ForgeGradle environment is available.
- Include the exact Minecraft, Forge, TaCZ and addon versions when reporting compatibility problems.

## Code guidelines
- Query TaCZ gun, attachment and stat data at runtime; avoid hardcoded weapon-pack IDs and values.
- Treat optional addons as optional and guard integrations accordingly.
- Avoid crashing the client when an unfamiliar weapon model, item or attachment is encountered.
- Do not add assets copied from other games or third-party mods without permission.
- Do not commit build output, run directories, credentials or local configuration.

## Pull requests
Describe the change, testing performed, known limitations and any relevant screenshots. A successful standalone test run is not a substitute for a full in-game test.
