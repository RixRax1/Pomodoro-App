# Pomodoro App

A simple desktop Pomodoro timer built with Python and Tkinter.

The app includes:

- 25 minute focus sessions
- 5 minute short breaks
- 20 minute long breaks
- Visual session checkmarks
- A small Tkinter desktop UI

## Requirements

- Python 3.14
- Tkinter
- PyInstaller, only needed for building desktop apps

On macOS with Homebrew:

```bash
brew install python@3.14 python-tk@3.14
```

## Run From Source

```bash
python pomodoro.py
```

If you use a virtual environment:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python pomodoro.py
```

## Download

Prebuilt versions can be downloaded from the GitHub Releases page:

```text
https://github.com/RixRax1/Pomodoro-App/releases
```

### macOS Security Warning

The macOS build is not Apple notarized. Because of that, macOS may show a warning that the app cannot be opened because Apple cannot verify it.

If you downloaded the app from this repository's Releases page and want to open it anyway:

1. Unzip `Pomodoro-macOS-v1.2.zip`
2. Right-click or Control-click `Pomodoro.app`
3. Select `Open`
4. Select `Open` again in the macOS warning dialog

If macOS still blocks it, remove the quarantine flag from the downloaded app:

```bash
xattr -dr com.apple.quarantine ~/Downloads/Pomodoro.app
open ~/Downloads/Pomodoro.app
```

## Build For macOS

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build the app:

```bash
python -m PyInstaller --noconfirm --clean --windowed --name Pomodoro --add-data "tomato.png:." pomodoro.py
```

The app will be created at:

```text
dist/Pomodoro.app
```

Open it with:

```bash
open dist/Pomodoro.app
```

## Build For Windows

Run this on Windows:

```bash
pyinstaller --noconfirm --clean --windowed --name Pomodoro --add-data "tomato.png;." pomodoro.py
```

The Windows build will be created in the `dist` folder.

## Releases

Generated build folders are not committed to the repository. If downloadable Windows or macOS builds are needed, upload them under GitHub Releases.
