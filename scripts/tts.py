#!/usr/bin/env python3
"""Local text to speech for a Short's narration: script in, voice WAV out.

  python3 scripts/tts.py script.txt -o voice.wav
  python3 scripts/tts.py --text "Creeper or zombie? Neither." -o voice.wav
  python3 scripts/tts.py script.txt -o voice.wav --voice en_GB-alba-medium --speed 0.95

Engines (--engine, default auto: the first one installed):
  piper   (default, fully offline, fast on CPU)  pip install piper-tts
  kokoro  (better quality, needs more)            pip install kokoro soundfile  (+ espeak-ng)
  espeak  (robotic fallback, always there on Linux)

Piper voices download once into models/piper/ from the rhasspy/piper-voices page
(a voice is ~60 MB; en_US-lessac-medium is the default). The output is the plain
WAV the editor takes as "voice" in edit.json; the edit does the loudness pass.
"""
import argparse
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOICE_DIR = ROOT / "models" / "piper"
DEFAULT_VOICE = "en_US-lessac-medium"
HF = "https://huggingface.co/rhasspy/piper-voices/resolve/main"


def read_text(args):
    if args.text:
        return args.text
    p = Path(args.file)
    if not p.exists():
        sys.exit(f"no such script file: {p}")
    return p.read_text(encoding="utf-8").strip()


def piper_voice(name):
    """The voice's onnx + json, downloading them into models/piper/ if missing."""
    VOICE_DIR.mkdir(parents=True, exist_ok=True)
    model, config = VOICE_DIR / f"{name}.onnx", VOICE_DIR / f"{name}.onnx.json"
    if model.exists() and config.exists():
        return model, config
    # en_US-lessac-medium -> en/en_US/lessac/medium/en_US-lessac-medium.onnx
    try:
        lang_region, speaker, quality = name.split("-", 2)
        lang = lang_region.split("_")[0]
    except ValueError:
        sys.exit(f'voice "{name}" should look like en_US-lessac-medium')
    rel = f"{lang}/{lang_region}/{speaker}/{quality}/{name}"
    for f, suffix in ((model, ".onnx"), (config, ".onnx.json")):
        if f.exists():
            continue
        url = f"{HF}/{rel}{suffix}"
        print(f"downloading {name}{suffix} ...", flush=True)
        try:
            with urllib.request.urlopen(url) as r, open(f, "wb") as out:
                shutil.copyfileobj(r, out)
        except Exception as e:
            f.unlink(missing_ok=True)
            sys.exit(f"couldn't download voice {name} from HuggingFace ({e}): check the name, or the internet connection")
    return model, config


def piper_available():
    if shutil.which("piper"):
        return True
    try:
        import piper  # noqa: F401
        return True
    except ImportError:
        return False


def say_piper(text, out, voice, speed):
    model, config = piper_voice(voice)
    cmd = ["piper", "-m", str(model), "-c", str(config), "-f", str(out)]
    if not shutil.which("piper"):   # installed as a library, no console script on PATH
        cmd = [sys.executable, "-m", "piper"] + cmd[1:]
    if speed != 1.0:
        cmd += ["--length-scale", f"{1.0 / speed:.3f}"]   # length scale: bigger = slower
    r = subprocess.run(cmd, input=text.encode("utf-8"))
    if r.returncode != 0:
        sys.exit("piper failed (see the message above)")


def say_kokoro(text, out, voice, speed):
    try:
        from kokoro import KPipeline
        import soundfile as sf
    except ImportError:
        sys.exit("kokoro isn't installed: pip install kokoro soundfile (and espeak-ng)")
    pipe = KPipeline(lang_code=voice[0] if voice[:1] in "ab" else "a")   # 'a' = American English
    chunks = [audio for _, _, audio in pipe(text, voice=voice, speed=speed)]
    if not chunks:
        sys.exit("kokoro made no audio")
    import numpy as np
    sf.write(str(out), np.concatenate(chunks), 24000)


def say_espeak(text, out, voice, speed):
    exe = shutil.which("espeak-ng") or shutil.which("espeak")
    if not exe:
        sys.exit("espeak-ng isn't installed either: install piper (pip install piper-tts) for a good voice")
    subprocess.run([exe, "-w", str(out), "-s", str(int(165 * speed)), text], check=True)


ENGINES = {"piper": (say_piper, piper_available), "kokoro": (say_kokoro, lambda: _has("kokoro")),
           "espeak": (say_espeak, lambda: bool(shutil.which("espeak-ng") or shutil.which("espeak")))}


def _has(mod):
    try:
        __import__(mod)
        return True
    except ImportError:
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", help="the script text file (or use --text)")
    ap.add_argument("--text", help="speak this instead of a file")
    ap.add_argument("-o", "--out", default="voice.wav", help="output WAV (default voice.wav)")
    ap.add_argument("--engine", choices=["auto", *ENGINES], default="auto")
    ap.add_argument("--voice", help=f"engine voice (piper default {DEFAULT_VOICE}; kokoro default af_heart)")
    ap.add_argument("--speed", type=float, default=1.0, help="1 = normal, 0.9 = slower, 1.1 = faster")
    a = ap.parse_args()
    if not a.file and not a.text:
        ap.error("give a script file or --text")
    text = read_text(a)
    if not text:
        sys.exit("the script is empty")
    order = [a.engine] if a.engine != "auto" else [e for e, (_, ok) in ENGINES.items() if ok()]
    if not order:
        sys.exit("no TTS engine found: pip install piper-tts (or pass --engine espeak)")
    engine = order[0]
    fn, _ = ENGINES[engine]
    voice = a.voice or (DEFAULT_VOICE if engine == "piper" else "af_heart")
    out = Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    print(f"{engine}: {len(text.split())} words -> {out}", flush=True)
    fn(text, out, voice, a.speed)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
