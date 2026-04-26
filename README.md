# html-to-exe

> 将 HTML 网页一键打包成 Windows `.exe` 可执行文件的 WorkBuddy Skill

目标机器**无需安装 Python**，双击 exe 即用。

---

## 效果演示

```
用户说："帮我把这个 HTML 打包成 exe"
AI 自动完成：
  ✅ 检测并下载外网 CDN 资源（Chart.js / Google Fonts 等）
  ✅ 修改 HTML 引用为本地路径
  ✅ 生成本地服务器启动脚本
  ✅ 调用 PyInstaller 打包
  ✅ 输出单个可执行的 .exe 文件
```

---

## 工作原理

exe 内部封装了：
1. 一个轻量 Python HTTP 服务器（server.py）
2. 你的 HTML 文件和所有依赖资源

运行时：自动启动服务器 → 用 `http://localhost:端口` 访问页面，解决 `file://` 协议的各种限制。

---

## 安装方法

### 方法一：直接复制文件夹

1. 下载本仓库（点右上角 Code → Download ZIP）
2. 解压，把 `html-to-exe` 文件夹复制到：
   ```
   C:\Users\你的用户名\.workbuddy\skills\
   ```
3. 重启 WorkBuddy，skill 自动加载

### 方法二：命令行克隆

```bash
git clone https://github.com/christineinhub/html-to-exe.git "C:\Users\你的用户名\.workbuddy\skills\html-to-exe"
```

---

## 使用方法

安装完成后，直接对 AI 说：

```
帮我把 xxx.html 打包成 exe
```

触发词包括：打包成 exe、做成 exe、封装成程序、html 转 exe、把网页变成桌面应用

---

## 前置条件

- **操作系统**：Windows（PyInstaller 在 Windows 上打包 exe）
- **Python**：需要安装 Python 3.8+，并勾选"Add to PATH"
  - 下载地址：https://www.python.org/downloads/
- **PyInstaller**：Skill 会自动安装，也可以手动提前安装：
  ```bash
  pip install pyinstaller
  ```

---

## 注意事项

- `--name` 参数不要使用中文，避免编码问题；exe 生成后可手动改名
- HTML 中所有外网 CDN 引用（Chart.js、Vue、Bootstrap 等）必须本地化
- 生成的 exe 约 8~15MB（包含 Python 运行时），属于正常大小
- 如目标机器提示缺少 `VCRUNTIME140.dll`，安装 [VC++ 运行库](https://learn.microsoft.com/zh-cn/cpp/windows/latest-supported-vc-redist) 即可

---

## 文件结构

```
html-to-exe/
├── SKILL.md          # Skill 主配置和完整打包流程说明
├── README.md         # 本文件
└── assets/
    └── server.py     # 通用本地服务器模板
```

---

## License

MIT License — 自由使用和修改，保留 License 声明即可。

---

## 作者

[@christineinhub](https://github.com/christineinhub)

如有问题，欢迎提 Issue！
