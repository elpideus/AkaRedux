#!/usr/bin/env python3
"""AkaRedux: setup (--prepare) and play (--lang)."""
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
    ap.add_argument("--game"); ap.add_argument("--data", required=True)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--fullscreen", action="store_true")
    a = ap.parse_args()
    data = a.data
    if a.prepare:
        rom = read_rom(a.game)
        # remember the verified copy so Play can rebuild without asking again
        os.makedirs(data, exist_ok=True)
        shutil.copyfile(a.game, os.path.join(data, "original.gb"))
        langs = list(patches())
        for i, l in enumerate(langs):
            print(f"progress {i/len(langs):.2f} Building {l}", flush=True)
            build(l, rom, data)
        print("progress 1 Done"); return
    lang = a.lang if a.lang in patches() else "en"
    out = os.path.join(data, "roms", lang + ".gb")
    if not os.path.exists(out):
        out = build(lang, read_rom(os.path.join(data, "original.gb")), data)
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
