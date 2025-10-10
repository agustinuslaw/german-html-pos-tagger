# Script to activate the virtual environment and run the Python script

Push-Location "$PSScriptRoot\.."

# Activate the virtual environment
. .\venv\Scripts\Activate.ps1
# Run the Python script forwarding all arguments from batch script %*
python -m src.main $args
# Deactivate the virtual environment
deactivate

Pop-Location