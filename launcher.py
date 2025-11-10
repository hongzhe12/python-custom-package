# launcher.py - 简洁版启动器（支持 PyInstaller --onefile）

import os
import sys
from pathlib import Path
import subprocess

# 获取 exe 或脚本所在目录
app_dir = Path(sys.executable).parent if getattr(sys, 'frozen', False) else Path(__file__).resolve().parent
os.chdir(app_dir)

# 构建路径
python_exe = app_dir / "python-embed" / "python.exe"
app_script = app_dir / "src" / "app.py"

# 启动应用
subprocess.run([python_exe, app_script])

# python -m pyinstaller --onefile --windowed  --icon "src/img/favicon.ico" launcher.py