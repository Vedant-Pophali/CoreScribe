# 🎙️ SelfHelpWhisper ✨

A local, low-latency, and featherweight Speech-to-Text (STT) pipeline using Faster Whisper. It runs entirely on your machine and types out your spoken words anywhere you want! 🚀

## 🌟 What This Project Does

This tool acts as a universal dictation application for your PC.

- **Universal Typing**: It listens to your voice and pastes the transcribed text directly into any active window (browser, word processor, code editor, Discord, etc.).
- **No Fillers**: It automatically removes filler words (like "um", "uh", "er", "ah", "like") through clever prompting directly in the transcription pipeline, ensuring a clean and professional transcript. 📝
- **Privacy-First**: Everything runs locally on your PC. No audio is ever sent to the cloud. 🔒

## 🧠 Models Used (And What We Ditch!)

- ✅ **Used**: We use **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** with the `small.en` model. We run it on your CPU with `int8` quantization to keep RAM usage incredibly low (~500MB) while maintaining great accuracy and lightning-fast speeds! ⚡
- ❌ **Not Used**: We **do not use** heavy external Large Language Models (like Ollama or GPT-4) for grammar correction or filler-word removal. Instead, we dramatically reduce computational cost by using Whisper's built-in `initial_prompt` feature to naturally enforce clean formatting and structure during the transcription phase itself! 💡

## 🚀 How to Clone & Use It on Your PC

Want to run this yourself? It's super easy! Just follow these steps:

### 1. Clone the Repository 💻

Open your terminal or command prompt and run:

```bash
git clone https://github.com/YOUR_USERNAME/SelfHelpWhisper.git
cd SelfHelpWhisper
```

*(Alternatively, just download the ZIP file from GitHub and extract it.)*

### 2. Setup the Environment 🛠️

We've included a handy setup script to install everything for you.
Open PowerShell, navigate to the folder, and run:

```powershell
.\stt_pipeline\setup.ps1
```

*(This creates a virtual environment and installs lightweight dependencies like `faster-whisper`, `SpeechRecognition`, `pyaudio`, and `pyperclip`.)*

### 3. Start the Pipeline ▶️

Once installed, simply double-click the `Start_Pipeline.bat` file in the main folder.
It will initialize the model in the background. Keep the command window open! 🖥️

### 4. Start Dictating! 🗣️

- Go to any text box where you want to type (Notepad, Discord, your browser, etc.).
- **Press `Ctrl + Space`** anywhere to start recording.
- Speak your mind! 🧠
- **Press `Ctrl + Space`** again to stop recording.
- Watch as your beautifully transcribed, filler-free text magically types itself out! ✨🎉
