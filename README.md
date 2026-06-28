# Voice Game Launcher 🎮🗣️

A lightweight Python-based voice assistant that listens to your microphone and automatically launches **Dota 2** or **Counter-Strike 2** via Steam based on your voice commands. 

The project features offline text-to-speech feedback using Google TTS and handles dynamic Windows audio stream locking seamlessly.

## Features
* **Speech Recognition:** Uses Google Speech Recognition API to accurately process Russian voice commands.
* **Voice Feedback:** Integrates `gTTS` to talk back to you in real-time.
* **Steam Integration:** Uses Steam URI protocols (`steam://run/`) to launch games instantly without needing absolute file paths.
* **Stable Audio Routing:** Optimized file-handling to prevent Windows `PermissionError` during media playback.

---

## How It Works



1. The script initializes and prompts you to speak.
2. It calibrates for ambient background noise to improve microphone accuracy.
3. Your voice is captured and sent to the Google API for transcription.
4. The script checks the transcribed text for keywords (*дота*, *кс*, etc.).
5. If a match is found, it plays a confirmation voice line and triggers the Steam bootstrapper.

---

## Prerequisites

Before running the project, make sure you have Python installed and your default system microphone properly configured in your OS settings.

### Dependencies
This project relies on the following external libraries:
* `SpeechRecognition` — for audio capturing and API communication.
* `PyAudio` — for microphone stream management.
* `gTTS` — for generating localized Google Text-to-Speech audio.
* `playsound` — for playing back `.mp3` confirmations.

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/voice-game-launcher.git](https://github.com/YOUR_USERNAME/voice-game-launcher.git)
   cd voice-game-launcher
Install the required packages:
    It is highly recommended to use a virtual environment (venv). Install the dependencies via requirements.txt:
    Bash

    pip install -r requirements.txt

    (Note: Ensure you are installing playsound==1.2.2 to avoid file locking bugs on Windows platforms).

    Run the application:
    Bash

    python main.py

Usage

    Start the script. You will hear: "Скажите что-то..." (Say something...).

    Speak clearly into your mic. Try saying: "Включи доту" or "Открой кс".

    The assistant will process your phrase, say "Вы сказали: [ваша фраза]", and launch the respective game through Steam.