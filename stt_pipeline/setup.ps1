# Create Python Virtual Environment (Optional but recommended)
Write-Host "Setting up Python environment..."
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install required Python packages
Write-Host "Installing Python libraries (faster-whisper, speechrecognition, pyaudio, ollama)..."
pip install --upgrade pip
pip install faster-whisper SpeechRecognition pyaudio pyperclip keyboard

# (Ollama installation and model pulling steps were removed to save computational cost)

Write-Host "Setup complete! You can now run python run_pipeline.py"
