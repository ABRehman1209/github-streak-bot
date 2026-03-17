@echo off
cd /d "%~dp0"
taskkill /F /IM python.exe 2>nul
start /b python dashboard.py
exit
