Param(
    [string]$PythonExe = "python"
)

$ErrorActionPreference = "Stop"

& $PythonExe -m pip install pyinstaller
& $PythonExe -m PyInstaller --noconfirm --clean --windowed --name "FAIRMIND_AI" `
    --add-data "data;data" `
    --add-data "reports;reports" `
    --add-data "exports;exports" `
    main.py
