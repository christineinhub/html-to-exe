#!/usr/bin/env python3
"""
期中复习打卡面板 - 本地服务器启动器
打包成 exe 后，双击即可运行，自动打开浏览器。
"""

import http.server
import socketserver
import webbrowser
import os
import sys
import threading
import time

# ============================================================
# 资源文件路径（兼容 PyInstaller 打包后的环境）
# ============================================================
def resource_path(relative_path):
    """获取资源的绝对路径，兼容开发环境和 PyInstaller 打包环境"""
    if hasattr(sys, '_MEIPASS'):
        # PyInstaller 打包后的临时目录
        return os.path.join(sys._MEIPASS, relative_path)
    # 开发环境：当前脚本所在目录
    return os.path.join(os.path.abspath("."), relative_path)

# ============================================================
# HTTP 请求处理器
# ============================================================
class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """自定义 HTTP 请求处理器，设置正确的 MIME 类型"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=resource_path(""), **kwargs)
    
    def end_headers(self):
        # 设置字符集，确保中文正常显示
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
        elif path.endswith('.jpg') or path.endswith('.jpeg'):
            return 'image/jpeg'
        else:
            return 'application/octet-stream'
    
    def log_message(self, format, *args):
        # 抑制请求日志，让控制台更干净
        pass

# ============================================================
# 主函数
# ============================================================
def main():
    PORT = 3000
    
    # 查找可用端口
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
    
    # 打印启动信息
    print("=" * 60)
    print("   期中复习打卡面板 - 本地服务器")
    print("=" * 60)
    print()
    print(f"  服务器端口 : {port}")
    print(f"  访问地址   : http://localhost:{port}/期中复习打卡面板.html")
    print()
    print("  提示：关闭此窗口即可停止服务器")
    print("=" * 60)
    print()
    
    # 延迟 1 秒后打开浏览器（确保服务器已启动）
    def open_browser():
        time.sleep(1)
        webbrowser.open(f'http://localhost:{port}/期中复习打卡面板.html')
    
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # 启动服务器（按 Ctrl+C 停止）
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止。")
        httpd.shutdown()

if __name__ == "__main__":
    main()
