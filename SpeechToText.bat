@echo off
cd /d D:\Whisper

call venv\Scripts\activate

set PATH=D:\Whisper\venv\Lib\site-packages\nvidia\cublas\bin;%PATH%
set PATH=D:\Whisper\venv\Lib\site-packages\nvidia\cudnn\bin;%PATH%

py app.py

pause