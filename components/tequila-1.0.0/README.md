Launcher VI uses Tequila 1.0.0 (GPL-3.0-or-later). See LICENSE and ATTRIBUTION.md.
Upstream https://git.gtahub.st/github/recompdev--tequila/src/tag/v1.0.0
Modified sources including the integrated settings panel are in panel-source.zip in this directory of https://github.com/aromaticdev/launcher-vi/tree/main/components/tequila-1.0.0
The stock UI is omitted. build.py repackages the original release on Windows with icon.ico and renames tequila.exe to gtavi.exe.
Panel build: launcher/ pnpm install --frozen-lockfile then pnpm run build. In launcher/src-tauri set TEQUILA_BUILD_ID=e5ae11a553eb-20261230034931 then cargo build --release --locked.
