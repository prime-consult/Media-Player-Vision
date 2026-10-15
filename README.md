# Media Player Vision

**VSA-aware media player for synchronized show playback** — playlist control, dual-display video, and audio-tone timing for Visual Show Automation (VSA) projects.

Built for operators who need a preview window, a fullscreen external display, and reliable sync between media files and Brookshire VSA timelines.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/UI-Tkinter-0EA5E9?style=flat-square" alt="Tkinter" />
  <img src="https://img.shields.io/badge/Playback-VLC-FF8800?style=flat-square&logo=vlcmediaplayer&logoColor=white" alt="VLC" />
  <img src="https://img.shields.io/badge/Sync-VSA%20%2B%2022kHz%20tone-14B8A6?style=flat-square" alt="VSA sync" />
  <img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT License" />
</p>

---

## Features

| Capability | What it does |
| --- | --- |
| **Playlist desk** | Build timed cue lists with description, path, drag-and-drop reorder, and JSON save/load |
| **Dual display** | Preview canvas in-app; fullscreen playback on a secondary monitor when available |
| **VLC engine** | Reliable video/audio decode via `python-vlc` for production-grade formats |
| **VSA bridge** | Launches Visual Show Automation, opens `.vsa` projects, and drives pause/resume via UI automation |
| **Tone sync** | Listens on VB-Cable for a **22 kHz** start tone, then aligns media to the detected cue |
| **Sync parameter** | Fine-tune offset (seconds) when video and VSA clocks need a constant correction |
| **Transport controls** | Image-button play / pause / stop with now-playing and runtime indicators |
| **PyInstaller ready** | Spec + numpy hook for packaging a standalone Windows build |

---

## Screenshots & layout

```
┌──────────────────────────────────────────────────────────────┐
│  Now Playing ……………   Run Time ………   Sync Param [0]          │
│  [＋]  [▶]  [❚❚]  [■]                                         │
├────────────────────────────┬─────────────────────────────────┤
│  Time │ Description │ Path │   Video Preview (VLC)           │
│  …cue list / events…       │   Set Placeholder               │
│                            │   [canvas 450×300]              │
└────────────────────────────┴─────────────────────────────────┘
         External display → fullscreen second monitor
```

---

## Requirements

### System

- **Windows** (VSA path and `pygetwindow` / `pyautogui` integrations target Windows)
- [VLC media player](https://www.videolan.org/vlc/) installed (default: `C:\Program Files\VideoLAN\VLC\`)
- [Visual Show Automation Professional](https://www.brookshiresoftware.com/) (optional but required for `.vsa` cues)
- [VB-Audio Virtual Cable](https://vb-audio.com/Cable/) when using 22 kHz tone detection

### Python

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Quick start

```bash
git clone https://github.com/prime-consult/Media-Player-Vision.git
cd Media-Player-Vision
pip install -r requirements.txt
python app.py
```

1. Right-click the playlist → **Add** media (`.wav`, video, or `.vsa`)
2. Set **Sync Param** if you need a fixed offset (seconds)
3. Press **Play** — preview runs in-window; the external canvas goes fullscreen on monitor 2 when present
4. Use **File → Save** to persist the cue list as JSON

---

## How sync works

For `.vsa` items the player:

1. Starts (or attaches to) `VSA.exe`
2. Opens the project and begins listening on the VB-Cable input for a **22 kHz** tone
3. Starts VLC preview + external players
4. Computes the delta between video start and tone detection, then applies **Sync Param**
5. Seeks forward or delays playback so show media and VSA stay locked

Use tone sync when the automation timeline — not a wall-clock button press — should define “zero.”

---

## Project structure

```text
Media-Player-Vision/
├── app.py                 # Main Tkinter + VLC + VSA application
├── app.spec               # PyInstaller build specification
├── requirements.txt       # Python dependencies
├── hooks/
│   └── hook-numpy.py      # PyInstaller numpy runtime hook
├── photo/
│   ├── add.png            # Transport / cue icons
│   ├── play.png
│   ├── pause.png
│   └── stop.png
└── README.md
```

---

## Build a Windows executable

With VLC installed and paths in `app.spec` matching your machine:

```bash
pip install pyinstaller
pyinstaller app.spec
```

Output lands under `dist/app/`. Adjust `binaries` / `datas` in `app.spec` if VLC lives outside the default Program Files location.

---

## Configuration notes

| Setting | Location | Notes |
| --- | --- | --- |
| VSA executable | `app.py` → `vsa_exe_path` | Defaults to Brookshire Professional install path |
| Tone frequency | `TONE_FREQ = 22000` | Match your show’s start tone |
| VB-Cable device | Auto-detected by name containing `CABLE` | Ensure Cable Output is the Windows default input for the detector |
| Placeholder image | **Set Placeholder** button | Shown when idle / between cues |

---

## Stack

- **Python** · **Tkinter / ttk** — desktop UI
- **python-vlc** — media playback & seek
- **OpenCV / NumPy / SciPy / PyAudio** — FPS helpers & FFT tone detection
- **PyAutoGUI · PyGetWindow · psutil** — VSA window control
- **Pillow · screeninfo** — icons and multi-monitor geometry
- **PyInstaller** — distributable packaging

---

## License

MIT © [PrimeConsult](https://github.com/prime-consult) / Heitech

---

## Contact

Consulting & custom show-control tooling:

- **GitHub:** [prime-consult](https://github.com/prime-consult)
- **Portfolio:** [my-porftolio-two.vercel.app](https://my-porftolio-two.vercel.app)
- **Email:** [william.prime.talent@gmail.com](mailto:william.prime.talent@gmail.com)
