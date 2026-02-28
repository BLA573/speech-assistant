# Python Speech Assistant

A simple voice assistant script that listens through your microphone, recognizes speech, and responds using text-to-speech in multiple languages (`en`, `am`, `ja`).

## What this project does

The assistant can:
- Greet you in the selected language
- Tell the current time (voice command: `what time is it`)
- Introduce itself (voice command: `who are you` / `what is your name`)
- Search Google (voice command includes `search`)
- Open a map location in browser (voice command includes `find` or `location`)
- Exit gracefully (voice command: `exit`)

## Technologies and libraries used

### 1) Speech recognition
- **Library:** `SpeechRecognition` (`speech_recognition` import)
- **Purpose:** Captures microphone audio and converts speech to text using Google Web Speech API (`recognize_google`).

### 2) Text-to-speech (TTS)
- **Library:** `gTTS`
- **Purpose:** Converts assistant response text into an MP3 file in the selected language.

### 3) Audio playback
- **Library:** `pygame`
- **Purpose:** Plays generated MP3 responses with `pygame.mixer`.

### 4) Browser integration
- **Built-in module:** `webbrowser`
- **Purpose:** Opens Google Search and Google Maps URLs from voice commands.

### 5) File + process utilities
- **Built-in modules:** `os`, `glob`, `time`
- **Purpose:**
  - Delete temporary voice files
  - Redirect stderr to a log file (`rcogniz.log`)
  - Read current time (`ctime`)

## How the script works (step-by-step)

1. **Imports and setup**
   - Creates a global recognizer: `r = sr.Recognizer()`.
   - Defines language phrase dictionaries in English, Japanese, and Amharic.

2. **Startup cleanup and logging**
   - `cleanup_voice_temp_files()` removes old temporary MP3 files matching `voice_*.mp3`.
   - `append_process_errors()` redirects process errors (stderr) to `rcogniz.log`.

3. **Language selection**
   - Prints: `choose language en, am, ja`
   - Reads your language input and stores it in `lang`.

4. **Greeting**
   - Speaks language-specific greeting from `phrases[lang]["greeting"]`.

5. **Main loop**
   - Continuously records voice via `recored_audio()`.
   - Sends recognized text to `respond()`.

6. **Command handling (`respond`)**
   - Normalizes text to lowercase and trims spaces.
   - Matches command phrases and performs the related action:
     - Time → speak current time
     - Identity → speak introduction
     - Search → ask what to search, open Google results
     - Location → ask location, open Google Maps
     - Exit → say goodbye and stop program
     - Otherwise → say "not understood"

## Installation

> Recommended Python version: 3.9+

### 1) Create and activate a virtual environment (optional but recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Linux system package note (important)

For microphone support, `PyAudio` may need PortAudio development headers:

```bash
sudo apt update
sudo apt install -y portaudio19-dev python3-pyaudio
```

If `PyAudio` still fails to build, try:

```bash
pip install pip setuptools wheel
pip install pyaudio
```

## Usage

Run:

```bash
python3 main.py
```

Then:
1. Enter a language code: `en`, `am`, or `ja`
2. Speak a supported command

## Example voice commands

- `what time is it`
- `who are you`
- `search`
- `find`
- `location`
- `exit`

## Current behavior notes

- The script currently recognizes command keywords in English.
- TTS output language follows the selected `lang`.
- Search and Maps open in your default browser.
- Errors from the process are appended to `rcogniz.log`.

## Known limitations / potential improvements

- Function name typo: `recored_audio` (works, but could be renamed to `record_audio` for clarity).
- Temporary file naming in `speak()` currently creates random names like `1234.mp3`; startup cleanup targets `voice_*.mp3`, so old random files are not fully covered.
- `pygame.mixer.init()` is called every time `speak()` runs; initializing once would be more efficient.
- Language-specific command matching could be added for `am` and `ja` command words.

## Project files

- `main.py` – main voice assistant logic
- `requirements.txt` – Python dependencies
- `README.md` – setup and usage documentation
