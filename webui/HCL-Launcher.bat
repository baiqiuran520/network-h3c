@echo off
chcp 65001 >nul
title HCL Launcher
setlocal EnableExtensions
rem =====================================================================
rem  H3C Skill portable Web UI launcher (no hardcoded install path).
rem  Double-click -> start local Web UI -> open browser automatically.
rem  Extra args are passed through, e.g. --port 18766 --selfcheck
rem  Device power-on is ALWAYS manual; this script never boots devices.
rem =====================================================================
set "HERE=%~dp0"
set "PYCMD="

rem 1) py launcher: never a Microsoft Store stub
where py >nul 2>nul
if not errorlevel 1 call :probe "py" "-3"

rem 2) python on PATH, skipping the WindowsApps Store alias
if not defined PYCMD (
  for /f "delims=" %%P in ('where python 2^>nul') do (
    echo %%~fP | findstr /I /C:"WindowsApps" >nul
    if errorlevel 1 if not defined PYCMD call :probe "%%~fP" ""
  )
)

rem 3) common install locations (no hardcoded username)
if not defined PYCMD (
  for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
    if exist "%%~fD\python.exe" call :probe "%%~fD\python.exe" ""
  )
)
if not defined PYCMD (
  for /d %%D in ("%ProgramFiles%\Python3*") do (
    if exist "%%~fD\python.exe" call :probe "%%~fD\python.exe" ""
  )
)
if not defined PYCMD (
  for /d %%D in ("%ProgramFiles(x86)%\Python3*") do (
    if exist "%%~fD\python.exe" call :probe "%%~fD\python.exe" ""
  )
)

if not defined PYCMD (
  echo [ERROR] Python 3.8+ was not found on this computer.
  echo   Download : https://www.python.org/downloads/
  echo   Install  : tick "Add Python to PATH" on the first screen.
  echo.
  pause
  exit /b 1
)

if not exist "%HERE%hcl_launcher_ui.py" (
  echo [ERROR] hcl_launcher_ui.py is missing.
  echo   Extract the WHOLE skill folder - it must contain webui\ and scripts\.
  echo.
  pause
  exit /b 2
)

cd /d "%HERE%"
echo [HCL Launcher] Starting the web UI, please keep this window open...
echo   Tip: append --selfcheck to see a full environment report.
echo.
set "PYTHONIOENCODING=utf-8"
%PYCMD% -u "%HERE%hcl_launcher_ui.py" %*
set "RC=%ERRORLEVEL%"
echo.
echo [HCL Launcher] exited with code %RC%. Press any key to close this window.
pause >nul
endlocal
exit /b %RC%

:probe
if defined PYCMD goto :eof
set "T1=%~1"
set "T2=%~2"
"%T1%" %T2% -c "import sys;raise SystemExit(0 if sys.version_info>=(3,8) else 1)" >nul 2>nul
if not errorlevel 1 set "PYCMD="%T1%" %T2%"
goto :eof
