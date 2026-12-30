# Launcher VI — Windows core and settings 1.1.4
Based on [Vodka Continued 1.1.4](https://git.gtahub.st/ClemEsBot1/vodka-continued/releases/tag/vodka-continued-1.1.4), commit 0209b943fd2b52faa66b208bb5c160a4d9d41fc4, GPL-3.0-or-later. See LICENSE and native notices in the archive.

The Windows executable was renamed to gtavi.exe and its icon replaced. Native tools, shader files and licenses are included. Run python build.py on Windows with the upstream vodka-continued-win64.zip beside it. The launcher installs the settings panel separately.

panel-source.zip includes the corresponding upstream sources and Launcher VI settings changes (theme, portable paths, preparation, SumoNoir, close behavior and launch integration). For the panel use VODKA_BUILD_ID=0209b943fd2b-20261229171539. In launcher run pnpm install --frozen-lockfile and pnpm run build. In launcher/src-tauri run cargo build --release --locked.
