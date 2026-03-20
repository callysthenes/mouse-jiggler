@echo off
echo Building debug version (with console window to see errors)...
pyinstaller --onefile --console --name MouseJigglerDebug mouse_jiggler_native_debug.py

echo.
echo Debug version built: dist\MouseJigglerDebug.exe
echo Run this to see what's happening!
echo.
pause
