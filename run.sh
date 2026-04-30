#!/usr/bin/env bash
# run.sh — Git Bash wrapper to run the Windows run.bat from this repo

# Change to the script directory
cd "$(dirname "$0")"

# Use pwd -W to get Windows path and call cmd.exe to execute the batch file
WINPATH_UNIX="$(pwd -W)/run.bat"
# convert to Windows backslashes
WINPATH="${WINPATH_UNIX//\//\\}"

echo "Launching run.bat via cmd.exe: $WINPATH"
# Use start with an empty title to open a new window and ensure the full path is quoted
cmd.exe /C "start \"\" \"$WINPATH\""
