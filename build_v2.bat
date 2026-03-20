@echo off
echo Installing PyInstaller...
pip install pyinstaller

echo.
echo Building Mouse Jiggler v2 (improved version)...
pyinstaller --onefile --noconsole --name MouseJiggler mouse_jiggler_v2.py

echo.
echo Done! Executable: dist\MouseJiggler.exe
echo.
echo To stop: Open Task Manager, find MouseJiggler.exe, and End Task
pause
