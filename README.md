# Darija & Arabic Media Subtitle Toolkit 🇲🇦

An open-source command-line tool built on `faster-whisper` to generate `.srt` subtitle files from Moroccan Darija and Arabic audio or video files.

## Features
- Transcribes Arabic and Moroccan Darija audio/video into standard `.srt` subtitles
- Runs locally on CPU using `faster-whisper` (no paid API keys required)
- Supports multiple Whisper model sizes (`tiny`, `base`, `small`, `medium`, `large-v3`)

## Installation
1. Make sure **Python 3.9+** and **FFmpeg** are installed on your computer.
2. Install the required package:
   ```bash
   pip install -r requirements.txt
