# launcher.py - 修改后的版本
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

# 启动应用（不显示控制台窗口）
if getattr(sys, 'frozen', False):
    # 打包后使用 CREATE_NO_WINDOW
    subprocess.run([python_exe, app_script], creationflags=subprocess.CREATE_NO_WINDOW)
else:
    # 开发时正常显示控制台
    subprocess.run([python_exe, app_script])


#  pyinstaller --onefile --windowed  --icon "src/img/favicon.ico" launcher.py