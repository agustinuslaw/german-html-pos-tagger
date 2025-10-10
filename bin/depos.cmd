@echo off

rem %~dp0 points to the directory that contains this file
set SCRIPT_PATH=%~dp0depos-exec.ps1

rem Note that 'Unrestricted' access necessary for network access otherwise use 'Bypass'
rem pass all arguments to powershell script
Powershell.exe -ExecutionPolicy Bypass -File %SCRIPT_PATH% %*