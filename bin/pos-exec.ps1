# Script to activate the virtual environment and run the Python script

# Adjust the path to your project directory as necessary
$env:APP_PATH = "C:\path\to\your\german-html-pos-tagger\"
Push-Location $env:APP_PATH

# Activate the virtual environment
. .\venv\Scripts\Activate.ps1
# Run the Python script forwarding all arguments from batch script %*
python -m src.main $args
# Deactivate the virtual environment
deactivate

Pop-Location