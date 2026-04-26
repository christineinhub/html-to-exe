---
name: html-to-exe
description: >
  将前端 HTML 网页（含 CSS/JS）打包成单个 Windows exe 可执行文件。
  当用户说"打包成 exe"、"做成 exe"、"封装成程序"、"html 转 exe"、"把网页变成桌面应用"时触发。
  支持纯静态 HTML（本地 HTTP 服务器方式运行），打包后双击即用，无需目标机器安装任何依赖。
---

# HTML to EXE Skill

将前端 HTML 网页打包成单个 Windows `.exe` 可执行文件，目标机器无需安装 Python 或任何依赖。

## 打包原理

用 PyInstaller 将以下文件打包成单个 exe：
1. 一个 Python HTTP 服务器脚本（`server.py`）
2. HTML 文件（通过 `--add-data` 打包进 exe）
3. 所有本地 JS/CSS 资源文件

exe 运行时：
- 自动解压资源到临时目录
- 启动内置 HTTP 服务器（随机可用端口）
- 自动打开默认浏览器访问页面
- 关闭 exe 时自动停止服务器

## 流程

### 1. 准备文件

**必须确保 HTML 不依赖外网 CDN：**
- 检查 HTML 中是否有 `https://cdn.xxx` 或外网资源引用
- 如有，**必须下载到本地**，并修改 HTML 引用为相对路径
- 常见需要本地化的：Chart.js、Vue.js、React、Bootstrap 等

**创建 `server.py`** — 复制到项目目录，内容见下方模板。

### 2. 打包 exe

运行 PyInstaller 命令：

```bash
# 确保 PyInstaller 已安装
python -m pip install pyinstaller -q

# 打包（替换文件名）
python -m PyInstaller \
  --onefile \
  --name=程序名 \
  --add-data "页面.html;." \
  --add-data "chart.min.js;." \   # 如有其他本地 JS/CSS，继续加 --add-data
  --hidden-import=charset_normalizer \
  --clean \
  --noconfirm \
  server.py
```

- `--name`：生成的 exe 文件名（不要有中文，避免编码问题）
- `--add-data "源文件;."`：每个需要打包进 exe 的资源文件都要加一条
- 如果 HTML 引用了多个本地文件，每个都要 `--add-data`

**生成的 exe 在 `dist/` 子目录下。**

### 3. 交付用户

- 只需要 `dist/程序名.exe` 这一个文件
- 复制到目标机器，双击运行
- 如目标机器报错"缺少 VCRUNTIME140.dll"，需安装 [VC_redist.x64.exe](https://learn.microsoft.com/zh-cn/cpp/windows/latest-supported-vc-redist)

## server.py 模板

```python
#!/usr/bin/env python3
"""HTML to EXE - 本地服务器启动器"""
import http.server
import socketserver
import webbrowser
import os
import sys
import threading
import time

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=resource_path(""), **kwargs)

    def end_headers(self):
        self.send_header('Content-Type', self.get_content_type())
        super().end_headers()

    def get_content_type(self):
        path = self.path.lower()
        if path.endswith('.html') or path == '/':
            return 'text/html; charset=utf-8'
        elif path.endswith('.js'):
            return 'application/javascript; charset=utf-8'
        elif path.endswith('.css'):
            return 'text/css; charset=utf-8'
        elif path.endswith('.json'):
            return 'application/json; charset=utf-8'
        elif path.endswith('.png'):
            return 'image/png'
        elif path.endswith(('.jpg', '.jpeg')):
            return 'image/jpeg'
        else:
            return 'application/octet-stream'

    def log_message(self, format, *args):
        pass

def main():
    PORT = 3000
    port = PORT
    while True:
        try:
            httpd = socketserver.TCPServer(("", port), MyHTTPRequestHandler)
            break
        except OSError:
            port += 1
            if port > PORT + 10:
                print("错误：无法找到可用端口！")
                sys.exit(1)

    print("=" * 60)
    print("   本地服务器已启动")
    print("=" * 60)
    print(f"\n  访问地址：http://localhost:{port}/页面.html")
    print(f"  提示：关闭此窗口即可停止服务器\n")

    def open_browser():
        time.sleep(1)
        webbrowser.open(f'http://localhost:{port}/页面.html')

    threading.Thread(target=open_browser, daemon=True).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止。")
        httpd.shutdown()

if __name__ == "__main__":
    main()
```

> ⚠️ 注意：将模板中的 `页面.html` 替换为实际的 HTML 文件名（两处）。

## 常见问题

**Q：目标机器双击 exe 没反应？**
A：用 cmd 运行 exe 看报错。常见原因：缺少 VC 运行库（安装 VC_redist.x64.exe）。

**Q：页面样式没了/JS 不工作？**
A：检查 HTML 是否有外网 CDN 引用，必须全部下载到本地并改引用路径。

**Q：exe 太大？**
A：PyInstaller 会打包整个 Python 运行时，约 8-15MB 是正常的。如果过大，检查是否误打包了不必要的文件。

**Q：中文文件名乱码？**
A：`--name` 参数不要用中文，exe 生成后手动改名即可。
