<div align="center">
  <img src="assets/banner.svg" alt="AkaRedux" width="100%">

  <p>🔴 <b>The original Japanese Pocket Monsters Aka, ready to play in one click, with an optional English translation</b> 🎮</p>

  <p>
    <a href="https://github.com/elpideus/AkaRedux/releases"><img src="https://img.shields.io/github/v/release/elpideus/AkaRedux?style=for-the-badge&color=e5393b" alt="Release"></a>
    <a href="https://github.com/elpideus/AkaRedux/releases"><img src="https://img.shields.io/github/downloads/elpideus/AkaRedux/total?style=for-the-badge&color=f97316" alt="Downloads"></a>
    <a href="https://github.com/elpideus/AkaRedux/stargazers"><img src="https://img.shields.io/github/stars/elpideus/AkaRedux?style=for-the-badge&color=eab308" alt="Stars"></a>
    <a href="https://github.com/elpideus/AkaRedux/commits/main"><img src="https://img.shields.io/github/last-commit/elpideus/AkaRedux?style=for-the-badge&color=8b5cf6" alt="Last commit"></a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Game_Boy-SGB_Enhanced-84cc16?style=for-the-badge&logo=nintendo&logoColor=white" alt="Game Boy">
    <img src="https://img.shields.io/badge/Platform-Linux-0ea5e9?style=for-the-badge&logo=linux&logoColor=white" alt="Linux">
    <img src="https://img.shields.io/badge/Works_with-RecompLauncher-22d3ee?style=for-the-badge" alt="RecompLauncher">
  </p>
</div>

---

**AkaRedux** packages *Pocket Monsters Aka* (Japan, SGB Enhanced) for [RecompLauncher](https://recomplauncher.com). 📥 Give it your own `.gb` dump once, press Play, and the game runs in [mGBA](https://mgba.io) with Super Game Boy borders and low-latency audio. 🇯🇵 Japanese is the default; 🇬🇧 an English translation is one setting away.

> [!IMPORTANT]
> **No game data is distributed.** 🛡️ You supply your own legally obtained ROM. Your original file is verified and never modified. The English option is applied to a *copy* on your machine.

---

## ✨ Features

- **🎮 One-click setup** — Drop in your `.gb`, it is checked and set up by RecompLauncher
- **🇯🇵 Original by default** — Plays your untouched Japanese ROM
- **🇬🇧 English on demand** — Pick *English (translation)* under Game Settings → Language; the patch is built on first play and cached
- **🖼️ SGB borders** — Super Game Boy borders enabled out of the box
- **🔊 Smooth audio** — Audio buffering tuned to avoid crackle and lag
- **🪟 Window or fullscreen** — Switch from the game's page
- **💾 Saves handled for you** — Backed up and synced by RecompLauncher; each language keeps its own save
- **🔍 Safe verification** — Only the exact v1.0 dump is accepted

---

## 📦 What you need

| | |
| --- | --- |
| **🕹️ ROM** | *Pocket Monsters - Aka (Japan) (SGB Enhanced).gb* — 512 KB, CRC32 `13652705` |
| **🚀 Launcher** | [RecompLauncher](https://recomplauncher.com) |
| **🖥️ Emulator** | [mGBA](https://mgba.io) (`mgba-qt`), or SameBoy |
| **🐍 Runtime** | Python 3 |
| **🐧 OS** | Linux |

---

## 🚀 How to play

1. 📥 Install **AkaRedux** in RecompLauncher
2. 🗂️ Drop your `.gb` on the setup screen (Easy Setup checks it)
3. 🌐 Optional: *Game Settings → Language* → **English (translation)**
4. ▶️ Press **Play**

Install mGBA first if you don't have it: `sudo pacman -S mgba-qt` · `sudo apt install mgba-qt` · or the `io.mgba.mGBA` Flatpak.

---

## 🖥️ Without RecompLauncher

No launcher needed. 🐧 Clone the repo (or download the release archive) and run:

```sh
git clone https://github.com/elpideus/AkaRedux && cd AkaRedux

# play Japanese (original)
./akaredux --rom "Pocket Monsters - Aka (Japan) (SGB Enhanced).gb"

# play English (translation)
./akaredux --rom "Pocket Monsters - Aka (Japan) (SGB Enhanced).gb" --lang en --fullscreen

# only make a patched ROM to use in any emulator or flashcart
./akaredux --rom "Pocket Monsters - Aka (Japan) (SGB Enhanced).gb" --lang en --output "Aka - English.gb"
```

Needs Python 3 (and mGBA or SameBoy for playing). `python3 play.py ...` works too, and so does Windows/macOS for `--output`. Your ROM is verified first and never modified; files are kept under `~/.local/share/AkaRedux` (change it with `--data`).

---

## 🧩 How it works

```text
your .gb ──► CRC32 + size check ──► stored as a copy in the game's data folder
                                        │
                  Japanese ─────────────┴──► plays the copy as it is
                  English  ──► BPS patch applied once ──► cached en.gb
```

Patching is a small built-in BPS applier (`lib/bps.py`) that verifies source, patch and result checksums.

---

## 🙏 Credits

- 🇬🇧 English translation patch by **rob64** (romhacking.net) — all credit to the original author
- 🎮 Emulation by [mGBA](https://mgba.io)
- 🚀 [RecompLauncher](https://recomplauncher.com) by elripalda

> [!NOTE]
> *Pocket Monsters* and *Pokémon* are trademarks of Nintendo, Creatures Inc. and GAME FREAK inc. This project is an unofficial fan setup and is not affiliated with them.
