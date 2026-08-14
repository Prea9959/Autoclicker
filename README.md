# AFK Autoclicker

A lightweight, Python-based autoclicker designed to prevent AFK kicks in games. It features built-in randomized delays to mimic human behavior and avoid basic anti-cheat detection.

## Features
* **Dual Action:** Clicks the left mouse button and taps a keyboard key simultaneously.
* **Customizable:** Set your own delays, keys, and randomization variance directly on startup, no configuration files needed.
* **Humanization:** Automatically adds random micro-delays (jitter) to your clicks so you don't look like a bot.
* **Convenient Hotkeys:** Start/pause `[` and exit `]` without having to Alt-Tab out of your game.

## 🚀 Quick Start (Windows)
The easiest way to use the autoclicker is to download the standalone executable.
1. Go to the **Releases** section on the right side of this repository.
2. Download `autoclicker.exe`.
3. Double-click to run it. 
*(Note: See the Antivirus Notice below if Windows blocks the file).*

## 💻 Running from Source
If you prefer to run the raw Python code yourself, follow these steps:
1. Ensure you have [Python](https://www.python.org/downloads/) installed.
2. Clone or download this repository.
3. Open your terminal/command prompt in the project folder and install the required library:
   ```bash
   pip install pynput
