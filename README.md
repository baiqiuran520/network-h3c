<div align="center">

# 🛰️ H3C 路由交换实验 Skill

### H3C Cloud Lab · Comware V7 · 工程生成 → 配置 → 验证 → 备份

> **一句话定位**：把「拉拓扑、开模拟器、敲配置、查邻居、留证据」变成一条可复现、可审计的流水线；
> **唯一不自动化的是设备开机**——那条线留给人。

<br>

[![Version](https://img.shields.io/badge/Version-v1.1-0e7490?style=for-the-badge&logo=github)](../../releases)
[![Python](https://img.shields.io/badge/Python-3.x-3776ab?style=for-the-badge&logo=python&logoColor=white)](scripts/)
[![Zero Deps](https://img.shields.io/badge/零依赖-标准库_only-0f9d8a?style=for-the-badge)](scripts/)
[![Manual Power](https://img.shields.io/badge/设备开机-人工-f59e0b?style=for-the-badge)](SKILL.md)
[![License](https://img.shields.io/badge/License-署名--非商用-1e80ff?style=for-the-badge)](THIRD_PARTY_NOTICE.md)

</div>

---

## 🧭 目录

| | | |
| --- | --- | --- |
| [① 为什么这么设计](#-为什么这么设计) | [② 六步主线](#-六步主线) | [③ 强制性四象限](#-强制性四象限) |
| [④ 能力矩阵](#-能力矩阵) | [⑤ Web UI 专栏](#-web-ui-专栏) | [⑥ 快速开始](#-快速开始) |
| [⑦ 目录结构](#-目录结构) | [⑧ 打包与分发](#-打包与分发) | [⑨ 实测要点](#-实测要点) |
| [⑩ 边界与免责](#-边界与免责) | [⑪ 版本与许可](#-版本与许可) | |

---

## ① 为什么这么设计

HCL 实验最容易翻车的地方不是命令写错，而是**"谁该做哪一步"没说清**：AI 抢着开机、用户被反复问参数、验证只挑好做的做、失败项被悄悄删掉。这套 Skill 先把边界钉死，再谈自动化。

| 设计取舍 | 常见做法 | 本 Skill 的做法 | 收益 |
| --- | --- | --- | --- |
| **开机归属** | 脚本顺手把设备也开了 | 设备开机**永远人工**，AI 只负责打开模拟器 / 载入工程 | 不越界、可复现、符合实验习惯 |
| **参数询问** | 每个参数都弹一次确认 | 能用固化规则推出唯一默认值的**直接做**；只有落盘目录、建桌面入口、真冲突才问 | 少打断，不牺牲控制权 |
| **验证取证** | 只跑能过的 `display` | 协议面展开 + 双向 `ping`/`tracert` 全做，**FAIL 单列**不换全绿 | 结论站得住、可复核 |
| **路径依赖** | 写死 `D:\h3c` 之类的本机路径 | 运行时发现 + `%~dp0` 自解析，整包搬到任何盘都能跑 | 换机器、换目录不返工 |

> 完整推理与历史教训见 `references/05-极限准则与需求守护.md`，逐阶段的强制/询问判定见 `references/07-完整工作流程与强制性清单.md`。

---

## ② 六步主线

```text
① 读需求，先报能力边界
      ↓
② 问前置：工程落盘目录 / 是否后期自己指定 / 建 bat 连 Web UI
      ↓
③ 是否个性化命名 → 通知用户双击 bat，手工点项目开模拟器
      ↓
④ 用户手工开机设备 → 告知 AI
      ↓
⑤ AI 自动对接 shell，全程展示工作流，预告 display 校验
      ↓
⑥ 校验完成 → 告知配置完成 → 按规范命名备份
```

| 步 | 谁做 | 动作要点 | 类型 |
| --- | --- | --- | --- |
| ① | AI | 通读新+老需求、检测冲突，首句告知能力边界 | 强制·自动 |
| ② | 用户回答 | 落盘目录（首次强制）、是否自定路径、是否建 `bat` | 需用户说明 |
| ③ | 用户手工 | 命名后双击 `bat` → Web UI → 点项目载入工程 | 强制·人工 |
| ④ | 用户手工 | **开机设备**；完成后告知 AI | 强制·人工 |
| ⑤ | AI | 扫端口 → 连终端全过程可见 → dry-run → 逐条下发 → `save force` | 强制·自动 |
| ⑥ | AI | `display` 取证 + 通信测试 + FAIL 单列 + 规范备份 + 自检 | 强制·自动 |

---

## ③ 强制性四象限

| 象限 | 含义 | 数量 | 典型项 |
| --- | --- | --- | --- |
| 🟦 **强制·自动** | AI 必须自己做，不打折 | 21 | 冲突检测、重扫端口、默认追踪基线、协议面展开、排错留档、交付前自检 |
| 🟩 **强制·纪律** | 红线 / 禁止项 | 10 | 不硬编码路径、不删项换全绿、终端不绑定 Xshell、不开机设备 |
| 🟧 **强制·人工** | 只有用户能做 | 2 | 手工开模拟器、**手工开设备** |
| 🟪 **需用户说明** | AI 必须停下问 | 9 | 落盘目录、建桌面入口、真冲突 / 特殊版本 / 特殊拓扑参数 |

> 一句话口诀：**能推出唯一默认值的直接做；只有四类才问；设备永远由人开机；跑不通就如实报 FAIL。**

---

## ④ 能力矩阵

<details open>
<summary><b>工程与启动</b></summary>

| 能力 | 说明 |
| --- | --- |
| 拓扑生成 | `topo.json` → `.net` + `project.json` + `DeviceConfig/*.cfg`；镜像同型号系列内默认取最新，跨系列冲突才问 |
| 项目索引 | 全局扫主工程目录 + 桌面/文档/下载/HCL/各盘符 + 页面添加的自定义路径，按真实路径去重 |
| 便携启动 | `webui/HCL-Launcher.bat` 自解析路径，解释器三级回退；桌面 bat 只做转发 |

</details>

<details open>
<summary><b>连接与配置</b></summary>

| 能力 | 说明 |
| --- | --- |
| 端口发现 | 每次重扫 telnet 端口（实测 `30001+`，不硬编码），`scripts/probe_devices.py` 认 sysname/接口 |
| 设备唤醒 | 回车 + `Ctrl+C` + `---- More ----` 自动翻页 |
| 下发与保存 | dry-run 预演 → 逐条下发 → 下发前备份 → `save force` |
| 默认基线 | 每台设备开 `ip ttl-expires enable` + `ip unreachables enable`，`tracert` 才有回显 |
| 终端展示 | Xshell / CRT / PuTTY / WindTerm 均可；HCL 共享 `CON 0`，AI 命令与终端窗口**双向同步可见** |

</details>

<details open>
<summary><b>验证与沉淀</b></summary>

| 能力 | 说明 |
| --- | --- |
| 协议面展开 | `display ospf peer verbose` / `interface` / `lsdb` / `routing` / `ip routing-table protocol ospf` |
| 通信测试 | 双向 Loopback 互 ping + 互联口直连 ping + 双向 `tracert` |
| FAIL 单列 | 不兼容命令、模拟器限制如实报，不删项、不包装成"已完成" |
| 规范备份 | `<设备名>配置文件-YYYYMM-HHMMSS.backup.cfg` |
| 知识库 | 183 份资料蒸馏 8 卷（实验库 99 + 本地实验手册 54 + NE/SE/IE-RS+ 教材 30），按主题检索命令、机制、排障 |
| 实战排错 | `troubleshooting/` 一个技术点一份 md，只记真实发生的现象/根因/修复/证据 |

</details>

---

## ⑤ Web UI 专栏

Web UI 单独放在 `webui/` 目录，职责只有一件事：**索引本机所有 `.net` 工程，点选即载入**。

| 组成 | 说明 |
| --- | --- |
| `hcl_launcher_ui.py` | 单文件内联 HTML/CSS/JS，纯标准库，无第三方依赖、无外部图片样式 |
| `HCL-Launcher.bat` | `%~dp0` 自解析路径 + 解释器三级回退，双击即用 |
| `README.md` | 目录说明、端点表、通用性约定 |

| 页面能力 | 说明 |
| --- | --- |
| 搜索框 | 按工程名/路径字母实时过滤，空格分隔多关键词 AND，`/` 聚焦、`Esc` 清空；只隐藏卡片不重建，**编号与打开索引始终对应** |
| 卡片 | 紧凑网格、hover 内侧青蓝渐变边框、开机动画、作者信息 |
| 性能面板 | 左右三列真实主机 CPU / 内存 / 磁盘 / 进程 / 句柄 / TCP，每 3 秒刷新 |
| 端点 | `/`、`/open`、`/status`、`/sysinfo`、`/roots/add`、`/roots/remove`、`/quit`（GET 自动转发 POST） |

> 服务只监听 `127.0.0.1`；设备开机仍手工，UI 不做任何自动开机。

---

## ⑥ 快速开始

```bash
# 0) 发现环境（HCL / VBox / 终端工具 / 工程目录）
python scripts/hcl_doctor.py --json

# 1) 生成工程到用户指定目录
python scripts/topo_gen.py generate --topo topo.json --projects-dir "<用户指定目录>"

# 2) 建桌面唯一快捷方式（改桌面，需用户同意）
python webui/hcl_launcher_ui.py --install
#    用户双击 → Web UI → 手工点项目载入 → 手工开机设备

# 3) 用户告知开机完成后，扫端口 + 认设备
python scripts/connect.py scan --host 127.0.0.1 --start 30001 --end 30030
python scripts/probe_devices.py --host 127.0.0.1 --ports 30001,30002

# 4) 空跑 → 下发 → 验证 → 规范备份
python scripts/deploy.py --dry-run --config lab_config.json
python scripts/deploy.py --config lab_config.json
python scripts/verify.py --config lab_config.json
python scripts/backup_config.py --config lab_config.json

# 5) 交付前一键自检
python scripts/h3c_skill_check.py
```

---

## ⑦ 目录结构

```text
h3c-skill/
├── SKILL.md                       # Agent 主提示词：铁律 / 硬规则 / 六步主线 / 强制性清单
├── README.md                      # 本页
├── THIRD_PARTY_NOTICE.md          # 来源与许可说明
├── CHANGELOG.md                   # 版本记录
├── webui/                         # ★Web UI 专栏（项目索引）
│   ├── hcl_launcher_ui.py
│   ├── HCL-Launcher.bat
│   └── README.md
├── scripts/                       # 命令行工具链
│   ├── topo_gen.py / hcl_launch.py / hcl_common.py
│   ├── connect.py / probe_devices.py / terminals.py
│   ├── deploy.py / verify.py / config_runner.py
│   ├── backup_config.py           # 规范命名备份
│   ├── pack_skill.py              # 整包打包 + 打包后自校验
│   ├── h3c_skill_check.py         # 一键自检
│   └── lab_config*.example.json
├── references/
│   ├── 01-工作流与能力边界.md … 05-极限准则与需求守护.md
│   ├── 06-RS知识库.md             # 总索引 / 主题检索 / 命令速查
│   ├── 07-完整工作流程与强制性清单.md
│   └── knowledge/                 # 8 个蒸馏分卷
├── troubleshooting/               # 实战排错留档（一个技术点一份 md）
├── assets/ · backups/ · deploy_logs/ · dist/   # 运行时产物（不入库）
└── launcher_roots.json            # UI 自定义搜索路径（运行时生成）
```

---

## ⑧ 打包与分发

```bash
cd h3c-skill
python scripts/pack_skill.py          # → dist/h3c-skill-v1.1.zip
python scripts/pack_skill.py --list   # 只列清单不打包
python scripts/pack_skill.py --out D:/share/h3c-skill.zip
```

- **不进包**：`__pycache__/`、`backups/`、`deploy_logs/`、`dist/`、`*.pyc` / `*.zip` / `*.log`
- **打包后自校验 17 个关键文件**（`SKILL.md`、`webui/` 三件、依赖 `hcl_common.py` / `hcl_picker.py`、配置/验证脚本、`references/06` + 知识库首卷等），缺任一项直接 `exit 2`
- **给别人用**：解压 → 双击 `webui\HCL-Launcher.bat` → 浏览器开 UI → 点项目载入；无需 `pip install`
- 所有路径运行时推导（`SKILL_ROOT` / `SCRIPTS_DIR` / `%~dp0`），**skill 整体搬到别的盘或换用户名都不影响运行**

---

## ⑨ 实测要点

| 现象 | 结论 / 处理 |
| --- | --- |
| 设备 telnet 在 `30001+` | 每次启动重新扫端口，不硬编码 |
| 首次开机卡自动配置向导 | `scripts/connect.py` 内置回车 + `Ctrl+C` 唤醒 |
| `screen-length 0 temporary` 报 `Unrecognized` | 该镜像不兼容，已从验证计划剔除；`scripts/connect.py` 自动翻页保证回显完整 |
| `tracert` 每跳全 `*` | 不是模拟器缺陷：Comware 默认不发 ICMP TTL 超时/不可达，逐台开 `ip ttl-expires enable` + `ip unreachables enable` 后恢复正常（已写入默认基线） |
| S5820V2 的 0 号口是管理口 | `scripts/topo_gen.py` 自动跳过，业务口从 `GE1/0/1` 起 |
| MSR36-20 子接口不支持 `dhcp select interface` | 单臂路由用全局地址池 + `dhcp select server` |
| `ping` / `tracert` 回显被截断 | 用长等待采集；上一条未完成时发下一条会串台 |

> 详细排查过程与证据见 `troubleshooting/` 下对应文档。

---

## ⑩ 边界与免责

- **设备的开机一律由用户手工完成**。AI 不提供、不承诺、不尝试任何形式的设备自动开机。
- 命令层只写 **H3C Comware V7**，不做跨厂商命令翻译。
- 本工具面向**模拟器实验与学习**；用于真实生产设备前请自行评估风险并先行备份。
- 作者与贡献者不对配置变更造成的业务中断负责。

---

## ⑪ 版本与许可

| 版本 | 说明 |
| --- | --- |
| **v1.1** | 公开版本号：Web UI 独立 `webui/` 专栏、整包分发、通用路径、规范备份、追踪基线、强制性清单 |

- 许可：**署名-非商业性使用**；二创须保留原作者署名，详见 `THIRD_PARTY_NOTICE.md`
- 作者：**白虬髯**
- 自检：`python scripts/h3c_skill_check.py` → 静态 63 项 + 12 个单测全绿

---

<div align="center">

**H3C 路由交换实验 Skill** · 让每一步都有证据，让边界始终清楚

</div>
