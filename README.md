# Python 嵌入式打包项目

使用 Python 嵌入式版本打包 PySide6 应用程序。

## 快速开始

### 1. 安装 pip（如需要）
```bash
wget https://bootstrap.pypa.io/get-pip.py
cd python-embed
.\python.exe get-pip.py
```

### 2. 安装依赖
```bash
cd python-embed
.\python.exe -m pip install -r ..\src\requirements.txt -t .\Lib\site-packages -i https://mirrors.aliyun.com/pypi/simple/
```

### 3. 运行应用
双击 `start.vbs`（无窗口启动）

## 项目结构
```
python-custom-package/
├── python-embed/     # 嵌入式Python
├── src/
│   ├── app.py
│   └── requirements.txt
└── start.vbs         # 无窗口启动
```

## 常用命令

**安装新包：**
```bash
.\python.exe -m pip install 包名 -t .\Lib\site-packages -i https://mirrors.aliyun.com/pypi/simple/
```

**生成依赖列表：**
```bash
.\python.exe -m pip freeze > ..\src\requirements.txt
```

## 注意事项
- 安装依赖必须使用 `-t .\Lib\site-packages` 参数
- 使用阿里云镜像加速下载
- 确保对 python-embed 目录有读写权限