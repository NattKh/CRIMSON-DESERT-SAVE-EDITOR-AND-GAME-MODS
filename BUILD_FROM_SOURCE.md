# Build from Source

## Prerequisites

- **Python 3.12+** from [python.org](https://www.python.org/downloads/)
  - **Do NOT use the Microsoft Store version** — it restricts site-packages and breaks PyInstaller
  - Check "Add Python to PATH" during install
- **pip packages**: `PySide6 lz4 cryptography Pillow pyinstaller`

## Windows

```bat
pip install PySide6 lz4 cryptography Pillow pyinstaller

:: Build Game Mods
cd CrimsonGameMods
python -m PyInstaller CrimsonGameMods.spec --noconfirm
:: Output: CrimsonGameMods\dist\CrimsonGameMods.exe

:: Build Save Editor
cd ..\CrimsonSaveEditor
python -m PyInstaller CrimsonSaveEditor.spec --noconfirm
:: Output: CrimsonSaveEditor\dist\CrimsonSaveEditor.exe
```

Or use `build.bat` inside `CrimsonGameMods/` — it clears caches and runs PyInstaller for you.

## Linux / SteamOS

```bash
sudo apt install python3 python3-pip git   # Debian/Ubuntu/SteamOS
pip install PySide6 lz4 cryptography Pillow pyinstaller

git clone https://github.com/NattKh/CRIMSON-DESERT-SAVE-EDITOR-AND-GAME-MODS.git
cd CRIMSON-DESERT-SAVE-EDITOR-AND-GAME-MODS/CrimsonGameMods

python -m PyInstaller CrimsonGameMods.spec --noconfirm
```

## macOS (Save Editor only)

Game Mods is not supported on macOS (prebuilt-only `dmm_parser` Rust extension). Unlike Windows, no native backend is prebuilt, so build `libparc_parser.dylib` first — requires Xcode Command Line Tools (`xcode-select --install`) and CMake (`brew install cmake`).

```bash
pip install PySide6==6.8.3 lz4 cryptography Pillow pyinstaller

# Build the native save backend (parc_parser)
cd CrimsonSaveEditorCpp
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --target parc_parser --config Release
cp build/libparc_parser.dylib ../CrimsonSaveEditor/libparc_parser.dylib

# Build Save Editor
cd ../CrimsonSaveEditor
python -m PyInstaller main.py --name CrimsonSaveEditor --windowed --noconfirm \
    --add-binary "libparc_parser.dylib:." \
    --add-data "locale:locale" --add-data "knowledge_packs:knowledge_packs" \
    $(ls *.json | sed 's/^/--add-data /;s/$/:./') \
    --add-data "localizationstring_eng_items.tsv:."
# Output: CrimsonSaveEditor/dist/CrimsonSaveEditor.app
```

Build only the `parc_parser` target — the other CMake targets are Windows-only (ImGui + DirectX). The bundled `.app` is ad-hoc signed; on first launch clear quarantine with `xattr -dr com.apple.quarantine CrimsonSaveEditor.app`.

## Note on native extensions

The tools use `dmm_parser` (Rust-based parser). Pre-built `.pyd` (Windows) and `.abi3.so` (Linux) binaries ship with the repo in `CrimsonGameMods/dmm_parser/`. You do not need Rust installed to build.

The Save Editor also uses a native C++ backend, `parc_parser`, for validated
save writes (source in `CrimsonSaveEditorCpp/`). Windows ships a prebuilt
`parc_parser.dll`; on **macOS** and **Linux** you build it yourself with CMake
(see the macOS section above), producing `libparc_parser.dylib` or
`libparc_parser.so`. Without it the editor is read-only (saving disabled).

## Troubleshooting

| Error | Fix |
|-------|-----|
| "Unable to locate PySide6/shiboken6 shared libraries" | You're using MS Store Python. Uninstall it and install from [python.org](https://www.python.org/downloads/) |
| `pip` not found | Re-run Python installer, check "Add Python to PATH" |
| `ModuleNotFoundError: No module named 'PySide6'` | Run `pip install PySide6` (make sure you're using the right pip — `python -m pip install PySide6`) |
| (macOS) Editor opens but "Saving is disabled" | `libparc_parser.dylib` isn't beside the app. Build it (see the macOS section) and copy it into `CrimsonSaveEditor/`. |
| (macOS) `"CrimsonSaveEditor" cannot be opened` / Gatekeeper block | Clear quarantine: `xattr -dr com.apple.quarantine CrimsonSaveEditor.app`, or right-click → Open on first launch. |
| (macOS) `ModuleNotFoundError: No module named 'crimson_rs'` | Expected — it's Game-Mods only and not needed to edit saves. It only surfaces if you trigger a Game-Mods feature. |
