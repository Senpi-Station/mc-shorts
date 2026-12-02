"""The engine's own small Python environment (pyenv/ next to tools/, made by `scene.py setup`): numpy and Pillow for the
editor and the smoothness check. A new Mac's python3 has neither, and Homebrew's refuses `pip install`, so the tools
re-start themselves under pyenv/ when it exists. Nothing here touches the user's own Python.
On Windows they also re-start in Python's UTF-8 mode, so plans, logs and captions are read and written as UTF-8 and not
in Windows' older default text encoding."""
import os
import sys
from pathlib import Path

PYENV = Path(__file__).resolve().parent.parent / "pyenv"
WIN = os.name == "nt"
PY = PYENV / ("Scripts/python.exe" if WIN else "bin/python3")
PACKAGES = ["numpy", "pillow", "yt-dlp", "certifi"]   # yt-dlp: the YouTube search (scripts/yt_search.py); certifi: its HTTPS on python.org Pythons


def inside():
    return Path(sys.prefix).resolve() == PYENV.resolve()


def reexec():
    """Run this script again under pyenv/'s python, if it exists and we aren't already in it (and on Windows, in UTF-8
    mode). os.execv doesn't replace the running process on Windows (the shell would see it end at once), so there the
    script runs as a child and its exit code is passed on."""
    py = PY if PY.exists() and not inside() and not os.environ.get("SCENE_NO_PYENV") else None
    if WIN:
        # ffmpeg from `winget install Gyan.FFmpeg` lands in WinGet's Links folder, which only terminals opened after the
        # install have on PATH: add it, so ffmpeg is found without restarting the terminal (or Claude Code)
        links = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / "Microsoft" / "WinGet" / "Links"
        if links.is_dir() and str(links) not in os.environ.get("PATH", ""):
            os.environ["PATH"] = os.environ.get("PATH", "") + os.pathsep + str(links)
        if py or not sys.flags.utf8_mode:
            import subprocess
            env = dict(os.environ, PYTHONUTF8="1")
            try:
                rc = subprocess.run([str(py or sys.executable), "-X", "utf8"] + sys.argv, env=env).returncode
            except KeyboardInterrupt:
                rc = 130
            sys.exit(rc)
        return
    if py:
        os.execv(str(py), [str(py)] + sys.argv)


def missing(python=None):
    """Which of numpy / Pillow / yt-dlp / certifi the given python (default: pyenv/ if it exists, else this one) can't import."""
    import subprocess
    py = python or (str(PY) if PY.exists() else sys.executable)
    out = []
    for mod, pkg in (("numpy", "numpy"), ("PIL", "pillow"), ("yt_dlp", "yt-dlp"), ("certifi", "certifi")):
        if subprocess.run([py, "-c", f"import {mod}"], capture_output=True).returncode != 0:
            out.append(pkg)
    return out


def make(say=print):
    """Create pyenv/ and install numpy, Pillow, yt-dlp and certifi into it (about 45 MB)."""
    import subprocess
    if not PY.exists():
        say("python packages: making the engine's own Python environment in pyenv/ ...")
        subprocess.run([sys.executable, "-m", "venv", str(PYENV)], check=True)
    need = missing(str(PY))
    if need:
        say(f"python packages: installing {', '.join(need)} into pyenv/ ...")
        subprocess.run([str(PY), "-m", "pip", "install", "--quiet", "--disable-pip-version-check"] + need, check=True)
    left = missing(str(PY))
    say("python packages: OK (numpy, Pillow, yt-dlp, certifi)" if not left else f"python packages: still missing {', '.join(left)}")
    return not left
