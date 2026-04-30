@echo off

echo Starting Project...

REM Start Backend
start cmd /k "cd backend && uvicorn main:app --reload"

REM Start Detection
start cmd /k "cd backend && python detector.py"

REM Start Frontend
start cmd /k "cd frontend && npm start"

echo Done! Check opened windows.
pause
