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
