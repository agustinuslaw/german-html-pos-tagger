# Script to activate the virtual environment and run the Python script

Push-Location "$PSScriptRoot\.."

# Activate the virtual environment
. .\venv\Scripts\Activate.ps1

# Ensure the output encoding is set to UTF-8 for proper clipboard handling
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# Store to clipboard
python -m src.main $args | Tee-Object -Variable captured | clip; 
Write-Output $captured

# Deactivate the virtual environment
deactivate

Pop-Location