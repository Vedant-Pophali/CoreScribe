@echo off
title Featherweight STT Pipeline
echo ==========================================
echo Starting Featherweight STT Pipeline...
echo ==========================================
echo.
echo Allocating minimal RAM and CPU to the launcher...
echo Activating local environment...

cd /d "D:\SelfHelpWhisper"
call .\.venv\Scripts\activate.bat

echo.
echo [STARTED]
echo The pipeline is running in the background. 
echo Press 'ctrl+space' anywhere to dictate!
echo Keep this window open.

python .\stt_pipeline\run_pipeline.py

pause
