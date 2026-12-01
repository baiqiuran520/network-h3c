# webui —— HCL 项目索引启动器（Web UI）

本目录专放图形化启动器，**唯一职责：索引本机所有 HCL 工程，点选即载入**。命令行、配置下发、验证等逻辑仍在 `../scripts/`。

```
webui/
├── hcl_launcher_ui.py    # 单文件 Web UI（HTML/CSS/JS 内联，纯标准库，无第三方依赖）
├── HCL-Launcher.bat      # 便携启动入口（%~dp0 自解析路径 + 解释器探测与版本校验）
└── README.md
```

> **必须整包复制**：`webui/` 和 `../scripts/` 要一起拿走。只拷 `webui/` 会给出明确提示，不再甩 traceback。

## 启动

| 方式 | 命令 |
| --- | --- |
| 双击（推荐） | `webui\HCL-Launcher.bat` |
| 命令行 | `python webui/hcl_launcher_ui.py` |
| 只起服务不起浏览器 | `python webui/hcl_launcher_ui.py --no-browser --port 18765` |
| 只验证命令不真启动 | `python webui/hcl_launcher_ui.py --dry-run` |
| 建桌面快捷方式 | `python webui/hcl_launcher_ui.py --install`（改桌面，需用户同意） |
| **换机器先跑这个** | `webui\HCL-Launcher.bat --selfcheck` |

## 通用性设计

- **路径全部运行时推导**，不写死盘符、用户名、个人工程路径：
  - `HERE` = 本目录，`SKILL_ROOT` = 上一级，`SCRIPTS_DIR = SKILL_ROOT/scripts`
  - 依赖模块通过 `sys.path` 动态加载，skill 整体搬到别的盘/目录仍可运行
  - HCL 安装位置来自注册表扫描或 exe 邻近目录，不再出现 `D:\h3c` 这种常量
- **解释器探测**：`py -3` → PATH 上的 `python`（跳过 WindowsApps 里会打开商店的假 exe）→ 常见安装目录。每个候选都实测 `import sys` 且版本 ≥ 3.8，避免"双击后闪一下商店就没了"。
- **配置可回退**：`launcher_roots.json` 优先写在 skill 根；若放在只读目录（Program Files、网络共享），自动改写到 `%LOCALAPPDATA%\HCL-Launcher\`。
- **工程索引**：主工程目录深度 5，其他目录（桌面/文档/下载/HCL 安装目录/OneDrive 桌面）深度 3，整次扫描有 6 秒时间预算和 8 秒结果缓存——大硬盘也不会卡在开页面上。
- **优雅降级**：找不到 `SimwareClient.exe` 或 `Projects` 目录时，页面照样打开并在顶部显示黄色提示；可以在页面里添加工程路径。不会再出现"窗口一闪就退出"。

## 自检：`--selfcheck`

换机器、换用户后先双击 `HCL-Launcher.bat --selfcheck`，会逐项打印：

```
[PASS] Python >= 3.8          3.9.5
[PASS] package layout         ...\scripts
[PASS] SimwareClient.exe      D:\h3c\HCL\SimwareClient.exe
[PASS] Projects dir           C:\Users\...\HCL\Projects
[PASS] config writable        ...\launcher_roots.json
[PASS] TCP port               127.0.0.1:18765 available
[PASS] browser                msedge.exe
[PASS] .net projects          15 found

RESULT: READY - the web UI can start on this machine
```

`FAIL` 必须修；`WARN` 是可降级项（例如没装 HCL 时页面仍可浏览工程）。

## 常见故障

| 现象 | 原因 / 处理 |
| --- | --- |
| 双击闪一下就没 | bat 被存成 LF 换行、或 Python 是商店假 exe。本包 bat 强制 CRLF + 纯 ASCII，且已跳过 WindowsApps。用 `--selfcheck` 复核。 |
| 没弹出浏览器 | 启动窗口会打印 `Browser: opened via ...` 和 URL；三层兜底都失败时会打印醒目的手动打开提示块。 |
| 提示整包缺失 | 只拷了 `webui/`；把 `scripts/` 一起拷过来，保持同级目录结构。 |
| 页面里工程是空的 | 点"添加路径"把你的工程目录加进去；或用 `--projects-dir <path>` 指定。 |
| 点"打开工程"报没找到 exe | 用 `--exe <SimwareClient.exe 完整路径>` 指定，或先安装 HCL。 |
| 端口被占用 | 自动在 18765 之后顺延最多 10 个；也可用 `--port 18766`。 |

## 页面能力

- 全局索引所有 `.net` 工程，按真实路径去重，卡片编号即打开索引
- 顶部搜索框：按工程名/路径字母实时过滤，空格分隔多关键词 AND，`/` 聚焦、`Esc` 清空
- 卡片 hover 内侧青蓝渐变边框；左右三列主机性能面板（CPU/内存/磁盘/进程/句柄/TCP，3 秒刷新）
- 端点：`/`、`/open`、`/status`、`/sysinfo`、`/roots/add`、`/roots/remove`、`/quit`（GET 自动转发 POST）

## 边界

- 只负责"打开模拟器 + 载入工程"，**设备开机永远由用户手工完成**
- 仅监听 `127.0.0.1`，不对外网开放
