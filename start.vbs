Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptPath = fso.GetParentFolderName(WScript.ScriptFullName)
WshShell.CurrentDirectory = scriptPath

' 使用PowerShell执行，更好的UTF-8支持
powerShellCommand = "powershell -ExecutionPolicy Bypass -NoProfile -Command ""& {chcp 65001 | Out-Null; .\python-embed\python.exe .\src\app.py}"""
WshShell.Run powerShellCommand, 0, False