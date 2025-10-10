@rem this file is used to run the Python script with the appropriate virtual environment
@rem adjust the path to your virtual environment and script as necessary
@rem add to PATH if needed
@echo off

set PS_SCRIPT=depos.ps1

rem %~dp0 points to the directory that contains this file
set SCRIPT_PATH=%~dp0\%PS_SCRIPT%

rem Note that 'Unrestricted' access necessary for network access otherwise use 'Bypass'
rem pass all arguments to powershell script
echo Running powershell script [%SCRIPT_PATH%]
Powershell.exe -ExecutionPolicy Bypass -File %SCRIPT_PATH% %*