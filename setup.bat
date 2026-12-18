@echo off
cd /d "%~dp0"
set PY=py
where py >nul 2>nul || set PY=python
%PY% -c "import sys; sys.exit(sys.version_info < (3, 7))" || (
    echo Python 3.7 or newer is required: https://www.python.org/downloads/
    pause
    exit /b 1
)
%PY% mailchecker.py --setup || (pause & exit /b 1)
echo.
echo Done. Run it with: %PY% mailchecker.py
pause
