# main.py - Simple Voice Assistant Demo using VOSK (Assignment Version)

import os
import queue
import sys
import time
import json
import subprocess
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# Path jahan model rakha hai
MODEL_PATH = r"C:\Users\Asus\OneDrive\Documents\voice_demo\models\en-small"

# Wake word
WAKE_WORD = "assistant"

# Queue audio data store karne ke liye
q = queue.Queue()

# Microphone se audio lene ke liye callback function
def audio_callback(indata, frames, time_info, status):
    if status:
        print("Status:", status, file=sys.stderr)
    q.put(bytes(indata))

# System ko bolne ke liye (TTS)
def say(text):
    cmd = [
        "powershell",
        "-Command",
        f"Add-Type –AssemblyName System.speech; "
        f"$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.Speak('{text}')"
    ]
    subprocess.Popen(cmd, shell=False)

# Main function
def main():
    print("Loading model...")
    model = Model(MODEL_PATH)
    print("Model loaded successfully ✅")

    device_info = sd.query_devices(kind='input')
    samplerate = int(device_info['default_samplerate'])
    rec = KaldiRecognizer(model, samplerate)
    rec.SetWords(False)

    print(f"Ready. Say the wake word: '{WAKE_WORD}'")

    with sd.RawInputStream(samplerate=samplerate, blocksize=8000, dtype='int16',
                           channels=1, callback=audio_callback):
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "")
                if text:
                    print("Recognized:", text)
                    if WAKE_WORD in text.lower():
                        print("Wake word detected ✅")
                        say("Yes, how can I help you?")
                        time.sleep(0.5)
                        print("Listening for your question (2 seconds)...")

                        # Record 2 seconds of voice
                        frames = sd.rec(int(2 * samplerate), samplerate=samplerate, channels=1, dtype='int16')
                        sd.wait()

                        # Save as temporary file
                        import wave
                        wf = wave.open("temp.wav", "wb")
                        wf.setnchannels(1)
                        wf.setsampwidth(2)
                        wf.setframerate(samplerate)
                        wf.writeframes(frames.tobytes())
                        wf.close()

                        # Recognize recorded query
                        wf = wave.open("temp.wav", "rb")
                        data_bytes = wf.readframes(wf.getnframes())
                        wf.close()

                        if rec.AcceptWaveform(data_bytes):
                            qres = json.loads(rec.Result())
                        else:
                            qres = json.loads(rec.FinalResult())

                        query_text = qres.get("text", "")
                        print("Query:", query_text)

                        if query_text:
                            say("You asked: " + query_text)
                        else:
                            say("Sorry, I could not understand.")
            else:
                pass


if __name__ == "__main__":
    main()
