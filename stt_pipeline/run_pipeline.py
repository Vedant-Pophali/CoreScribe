import os
import io
import wave
import sys
import pyaudio
import speech_recognition as sr
from faster_whisper import WhisperModel
import keyboard
import time
import pyperclip

# ==========================================
# 1. SETUP STT (faster-whisper)
# ==========================================
# We use the 'tiny.en' or 'base.en' model. It needs very little RAM (<200MB)
# We use the 'small.en' model. It needs a little more RAM (~500MB) but
# transcription is significantly better than 'base.en'
print("Loading Speech-to-Text Model (faster-whisper)...")
# Using int8 quantization to further reduce memory usage
whisper_model = WhisperModel("small.en", device="cpu", compute_type="int8")
print("STT Model loaded successfully.\n")

# ==========================================
# 2. (Removed Grammer Correction Step) 
# We now rely exclusively on Whisper's initial_prompt 
# to output clean text without fillers.
# ==========================================

# ==========================================
# 3. RECORD AND TRANSCRIBE
# ==========================================
def record_audio_chunk():
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 16000
    
    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)
                    
    print("\n---")
    print("Listening... (Press 'ctrl+space' again to stop recording and process.)")
    
    frames = []
    
    # Wait for the user to release the keys from starting
    while keyboard.is_pressed('ctrl+space'):
        time.sleep(0.01)
        
    try:
        while not keyboard.is_pressed('ctrl+space'):
            try:
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)
            except IOError:
                pass
    except KeyboardInterrupt:
        pass
        
    print("Recording stopped. Processing...")
    
    # Wait for the user to release the keys from stopping
    while keyboard.is_pressed('ctrl+space'):
        time.sleep(0.01)
    
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    if not frames:
        return None
        
    audio_data = b''.join(frames)
    return sr.AudioData(audio_data, RATE, 2)

def process_audio(audio_data):

    # 1. Convert speech_recognition AudioData to WAV format in memory
    wav_io = io.BytesIO(audio_data.get_wav_data())

    print("\n[Processing...] Transcribing audio with clean formatting prompt...")
    # 2. Transcribe with faster-whisper, using initial_prompt to remove fillers and ensure proper text structure
    segments, info = whisper_model.transcribe(
        wav_io, 
        beam_size=5,
        initial_prompt="This is a clean, precise transcript without filler words like um, uh, er, ah, or like. The speaker is an Indian male from South India in his early 20s, speaking clear, professional English."
    )
    
    clean_text = " ".join([segment.text for segment in segments]).strip()
    
    if not clean_text:
        print("[Skipping] No text transcribed.")
        return

    print(f"\n[Final Cleaned Text]:\n{clean_text}\n")
    print("=" * 50)
    
    # 4. Type it out!
    time.sleep(0.2)
    # Release modifier keys to avoid interference
    keyboard.release('ctrl')
    keyboard.release('shift')
    keyboard.release('alt')
    keyboard.release('space')
    
    # Use pyperclip to paste, as it is much faster than typing.
    # Restoring the old clipboard too quickly causes Windows to paste the old content, 
    # as the paste action is asynchronous. We leave the text in the clipboard.
    try:
        pyperclip.copy(clean_text)
        time.sleep(0.2) # Ensure the OS fully registers the new clipboard
        keyboard.press('ctrl')
        keyboard.press('v')
        keyboard.release('v')
        keyboard.release('ctrl')
    except Exception as e:
        print(f"[Error pasting text]: {e}")
        keyboard.write(clean_text)


# ==========================================
# MAIN LOOP
# ==========================================
def main():
    print("=====================================================")
    print(" Featherweight STT & Grammar Corrector ")
    print("=====================================================")
    print("Press Ctrl+C at any time to quit.\n")
    print("=====================================================")
    print("\nREADY! Press 'ctrl+space' anywhere on your PC to start recording. Press 'ctrl+space' again to stop & process.")
    
    try:
        while True:
            keyboard.wait('ctrl+space')
            audio = record_audio_chunk()
            if audio:
                process_audio(audio)
            print("\nREADY! Press 'ctrl+space' to start recording again.")
    except KeyboardInterrupt:
        print("\n\nExiting pipeline. Have a great day!")
        sys.exit(0)

if __name__ == "__main__":
    main()
