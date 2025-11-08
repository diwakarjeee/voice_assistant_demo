# Offline Voice Assistant (Wake Word: "Assistant")

A simple low-latency offline voice assistant demo using the VOSK library.  
The assistant listens for the wake word "assistant" and replies with "Yes, how can I help you?"

## Features
- Wake word detection
- Offline speech recognition
- Text-to-speech reply
- Works on Windows

## How to Run
1. Clone this repo
2. Install dependencies:
# pip install -r requirements.txt
3. Download VOSK small model and place inside `models/` folder
4. Run:

## Tools Used
- Python 3
- VOSK Speech Recognition
- SoundDevice (for mic input)
- Windows TTS (for speech)
