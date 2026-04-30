@echo off
REM Root run script to start backend (uvicorn), detector and frontend (npm start)

REM Ensure we run from the script directory
cd /d "%~dp0"

echo Starting Project windows...

REM Start Backend (uvicorn) in new window; uses Python launcher (py -3)
start "Backend" cmd /k "cd /d "%~dp0" && py -3 -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000"

REM Start Detector script in backend folder
start "Detector" cmd /k "cd /d "%~dp0backend" && py -3 detector.py"

REM Start Frontend: if node_modules missing, run npm install then start
start "Frontend" cmd /k "cd /d "%~dp0frontend" && if not exist node_modules (echo Installing frontend deps... & npm install) & npm start"

echo All start commands issued. Check opened windows for logs.
pause
