#!/usr/bin/env python3
"""AkaRedux. Standalone: play.py --rom Aka.gb [--lang en] [--output out.gb]. RecompLauncher uses --prepare/--data."""
import argparse, os, shutil, subprocess, sys, zlib
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "lib"))
import bps

AKA_V10_CRC = 0x13652705
LANGS = ("en", "es", "it", "pt", "pl", "zh", "ko")

def patches():
    d = os.path.join(here, "patches")
    return {f[:-4]: os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".bps")}

def build(lang, rom, data):
    out = os.path.join(data, "roms", lang + ".gb")
    if os.path.exists(out):
        return out
    os.makedirs(os.path.dirname(out), exist_ok=True)
    result = bps.apply(rom, open(patches()[lang], "rb").read())
    tmp = out + ".tmp"
    open(tmp, "wb").write(result); os.replace(tmp, out)
    return out

def read_rom(path):
    rom = open(path, "rb").read()
    if len(rom) == 0x80000 and zlib.crc32(rom) == AKA_V10_CRC:
        return rom
    print("wrong-input game That is not Pocket Monsters Aka (Japan) (SGB Enhanced), v1.0 "
          "(512 KB, CRC32 13652705). Choose your .gb dump of that exact release.")
    sys.exit(1)

def find_emulator():
    for exe in ("mgba-qt", "mgba", "sameboy"):
        p = shutil.which(exe)
        if p: return [p]
    if shutil.which("flatpak") and subprocess.run(["flatpak", "info", "io.mgba.mGBA"],
            capture_output=True).returncode == 0:
        return ["flatpak", "run", "io.mgba.mGBA"]
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--game", "--rom", dest="game", help="your Aka .gb (standalone use)")
    ap.add_argument("--data", help="data folder (default: per-user AkaRedux folder)")
    ap.add_argument("--output", help="only write the (patched) ROM here, do not launch")
    ap.add_argument("--lang", default="ja")
    ap.add_argument("--fullscreen", action="store_true")
    a = ap.parse_args()
    standalone = not a.prepare and a.game
    data = a.data or os.path.join(os.environ.get("XDG_DATA_HOME") or
        (os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "AkaRedux") if os.name == "nt"
         else os.path.expanduser("~/.local/share")), "AkaRedux") if not a.data else a.data
    if standalone:
        read_rom(a.game); os.makedirs(data, exist_ok=True)
        shutil.copyfile(a.game, os.path.join(data, "original.gb"))
    if a.prepare:
        rom = read_rom(a.game)
        # remember the verified copy so Play can rebuild without asking again
        os.makedirs(data, exist_ok=True)
        shutil.copyfile(a.game, os.path.join(data, "original.gb"))
        print("progress 1 Done"); return
    lang = a.lang if a.lang in patches() else "ja"
    orig = os.path.join(data, "original.gb")
    if lang == "ja":
        out = orig  # untouched original Japanese game
    else:
        out = os.path.join(data, "roms", lang + ".gb")
        if not os.path.exists(out):
            out = build(lang, read_rom(orig), data)
    if a.output:
        shutil.copyfile(out, a.output); print("Wrote", a.output); return
    emu = find_emulator()
    if not emu:
        print("No Game Boy emulator found. Install mGBA (e.g. `sudo pacman -S mgba-qt`, "
              "`apt install mgba-qt` or the io.mgba.mGBA Flatpak) and press Play again.")
        sys.exit(1)
    # saves are per language (text and save layout may differ); 
    sav = os.path.join(data, "saves", lang); os.makedirs(sav, exist_ok=True)
    cmd = emu + (["-f"] if a.fullscreen else []) + ["-C", f"savegamePath={sav}",
        "-C", f"savestatePath={sav}", "-C", "sgb.borders=1", "-C", "audioSync=1",
        "-C", "videoSync=0", "-C", "audioBuffers=2048", out]
    os.execvp(cmd[0], cmd)

if __name__ == "__main__":
    main()
