<div align="center">

# 🛰️ H3C 路由交换实验 Skill

### H3C Datacom Lab Skill · HCL + Comware V7

**一张拓扑图进去，一份带证据的实验报告出来。**

<br>

<p><a href="https://github.com/baiqiuran520/network-h3c/releases"><img src="https://img.shields.io/badge/Version-v1.1-0e7490?style=for-the-badge&logo=github" alt="Version v1.1"></a> <a href="https://www.h3c.com/cn/Service/Document_Software/Software_Download/Other_Product/H3C_Cloud_Lab/Catalog/HCL/"><img src="https://img.shields.io/badge/HCL-5.10-1d4ed8?style=for-the-badge" alt="HCL 5.10"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/SKILL.md"><img src="https://img.shields.io/badge/Comware-V7-0891b2?style=for-the-badge" alt="Comware V7"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/references/06-RS%E7%9F%A5%E8%AF%86%E5%BA%93.md"><img src="https://img.shields.io/badge/Datacom-RS-7c3aed?style=for-the-badge" alt="Datacom RS"></a> <a href="https://github.com/baiqiuran520/network-h3c/tree/main/scripts"><img src="https://img.shields.io/badge/%E9%9B%B6%E4%BE%9D%E8%B5%96-%E6%A0%87%E5%87%86%E5%BA%93_only-16a34a?style=for-the-badge" alt="零依赖 标准库 only"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/SKILL.md"><img src="https://img.shields.io/badge/%E8%AE%BE%E5%A4%87%E5%BC%80%E6%9C%BA-%E6%B0%B8%E8%BF%9C%E4%BA%BA%E5%B7%A5-f59e0b?style=for-the-badge" alt="设备开机 永远人工"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-%E7%BD%B2%E5%90%8D--%E9%9D%9E%E5%95%86%E7%94%A8--%E5%8F%AF%E4%BA%8C%E5%BC%80-e11d48?style=for-the-badge" alt="License 署名·非商用·可二开"></a></p>

<br>

| 🌍 语言 / Language |  |
|:---:|:---:|
| [**中文**](#-中文-chinese) | [**English**](#-english) |

</div>

---

## 目录 / Table of Contents

- [这是什么](#-这是什么)
- [它解决什么问题](#-它解决什么问题)
- [核心亮点](#-核心亮点)
- [和你手动做的区别](#-和你手动做的区别)
- [一次实验怎么跑](#-一次实验怎么跑)
- [覆盖范围](#-覆盖范围)
- [目录结构](#-目录结构)
- [使用条件](#-使用条件)
- [快速开始](#-快速开始)
- [实测踩坑](#-实测踩坑)
- [边界与不适用](#-边界与不适用)
- [版权与许可](#-版权与许可)
- [版本说明](#-版本说明)

---

## <a id="-中文-chinese"></a>🇨🇳 中文

![01 这是什么](https://img.shields.io/badge/-01_这是什么-0e7490?style=flat-square)

### 📌 这是什么

一个用于驱动 **H3C Cloud Lab（HCL）** 完成路由交换实验的技能包（Skill）。设备侧是 **Comware V7** 的 MSR 路由器与 S 系列交换机，实验跑在本机模拟器里。

它把一次实验所需的全部能力，沉淀为 **「方法论 + 技术参考 + 可运行脚本」** 三合一，覆盖从
**读需求 → 生成工程 → 载入 → 开机 → 配置 → 验证 → 备份** 的完整闭环。

> [!IMPORTANT]
> 中间只留一道人工闸门：**设备开机**。这不是能力不足，是刻意设计的边界——模拟器里开机是实验者的动作，工具不该代劳。

整条链路长这样——除了橙色那一步，其余全由脚本完成：

```mermaid
flowchart LR
    A["读需求<br/>查冲突 · 报边界"] --> B["生成工程<br/>.net / project.json / cfg"]
    B --> C["载入 HCL<br/>Web UI 点卡片"]
    C --> D["设备开机<br/>唯一人工闸门"]
    D --> E["扫描端口<br/>30001+ 认 sysname"]
    E --> F["批量下发<br/>逐条回显 → save force"]
    F --> G["四层取证<br/>+ 双向通信测试"]
    G --> H["规范备份<br/>时间戳 .backup.cfg"]
    style D fill:#fef3c7,stroke:#f59e0b,stroke-width:2px,color:#92400e
```

![02 它解决什么问题](https://img.shields.io/badge/-02_它解决什么问题-e11d48?style=flat-square)

### 💥 它解决什么问题

HCL 实验翻车，很少是因为命令敲错，而是下面这几件事没人管：

- **AI 抢着开机。** 脚本顺手把设备也点了，结果 GUI 没常驻，设备其实没起来，它还告诉你「已打开」。所以这里的设备开机**永远人工**，AI 只负责打开模拟器、载入工程、连上去配置。
- **每个参数弹一次窗。** 落盘目录、拓扑类型、进程号、区域号、router-id……十次确认之后，你已经忘了要做什么实验。所以能由固化规则推出唯一默认值的**直接做**，只有落盘目录、建桌面入口、真冲突才问。
- **验证只挑能过的做。** `display ospf peer` 是 Full，报告就写「全部正常」，可 `tracert` 一个回显都没有，那条默默消失了。所以协议面四层全展开，FAIL 单列，**不许删项换全绿**。
- **换个目录就跑不起来。** README 里写着 `D:\h3c\...`，你的 HCL 装在 `E:\tools\`，整包搬过去脚本全挂。所以路径运行时推导，搬到任何盘、任何用户名都能跑。

![03 核心亮点](https://img.shields.io/badge/-03_核心亮点-f59e0b?style=flat-square)

### ✨ 核心亮点

> 给一段拓扑描述 + 一个落盘目录，剩下的它来做——

| 阶段 | 自动完成 |
|:---:|:---|
| 🏗️ 生成工程 | `topo.json` → `.net` + `project.json` + `DeviceConfig/*.cfg`，镜像在同型号系列内自动取最新 |
| 🖥️ 索引载入 | Web UI 全局扫本机 `.net`，点卡片即载入，不用记路径 |
| 🔌 端口识别 | 按 PID 扫 `30001+`，再用 sysname 认设备，免手动对端口 |
| ⚙️ 批量下发 | dry-run 预演 → 逐条下发并回收显 → `save force` |
| ✅ 分阶段验证 | 邻居 / 接口 / LSDB / 路由四层 + 双向 `ping` / `tracert` |
| 💾 规范备份 | `<设备名>配置文件-YYYYMM-HHMMSS.backup.cfg` |

> [!TIP]
> **你只做三件事：给一个目录、点一次「打开工程」、手工把设备开机。**

![04 和你手动做的区别](https://img.shields.io/badge/-04_和你手动做的区别-7c3aed?style=flat-square)

### 🆚 和你手动做的区别

同一套 OSPF 双机实验，手动和用它，差别主要在这几个环节：

| 环节 | 手动做 | 用它 |
|:---|:---|:---|
| 建拓扑 | 拖节点、连线、改名、挑镜像，十几分钟 | 写 `topo.json`，脚本生成，几秒 |
| 找工程 | 翻文件夹 / 模拟器最近列表 | 网页索引，搜索即开 |
| 对端口 | 一个个 telnet 试，看提示符猜设备 | 自动认 sysname，出端口—设备映射表 |
| 敲配置 | 逐台逐条，漏一条查半天 | 批量下发 + 逐条回显 |
| 判断通没通 | `ping` 一下，通了就算完 | 四层协议面 + 双向通信测试 |
| 备份 | 手动复制，名字随手起 | 规范命名，时间戳防覆盖 |

![05 一次实验怎么跑](https://img.shields.io/badge/-05_一次实验怎么跑-0284c7?style=flat-square)

### 🧭 一次实验怎么跑

以两台 MSR36-20 直连跑 OSPF 为例，完整走一遍。先把「谁做什么」看清：

```mermaid
flowchart TD
    A["① AI 读需求<br/>查冲突 · 第一句报能力边界"]
    subgraph YOU["中间四步由你完成"]
        B["② 给一个落盘目录"]
        C["③ 双击 bat → Web UI 点项目"]
        D["④ 手工开机"]
    end
    subgraph BOT["最后两步回到 AI"]
        E["⑤ 扫端口 · 逐条下发 · save force"]
        F["⑥ display 取证 · 通信测试 · 备份 · 自检"]
    end
    A --> B --> C --> D --> E --> F
    style D fill:#fef3c7,stroke:#f59e0b,stroke-width:2px,color:#92400e
```

| 步 | 谁做 | 做什么 |
|:---:|:---:|:---|
| ① | AI | 读需求、查冲突、第一句报能力边界 |
| ② | 你 | 给一个落盘目录 |
| ③ | 你 | 双击 `bat` → Web UI → 点项目载入 |
| ④ | 你 | **手工开机**，完成后告诉 AI |
| ⑤ | AI | 扫端口 → 逐条下发 → `save force` |
| ⑥ | AI | `display` 取证 + 通信测试 + 规范备份 + 自检 |

> 生成工程几秒，下发 14 条/台，验证 6 条命令，最后拿到两份带时间戳的 `.backup.cfg`。

「跑完」不等于「跑对」。取证链路是固定的六层，少一层都不算完：

```mermaid
flowchart TD
    S["配置下发完成"] --> L1["① 邻居<br/>display ospf peer verbose"]
    L1 --> L2["② 接口<br/>display ospf interface"]
    L2 --> L3["③ LSDB<br/>display ospf lsdb"]
    L3 --> L4["④ 路由表<br/>display ospf routing"]
    L4 --> P["⑤ 双向 ping -a"]
    P --> T["⑥ 双向 tracert -a"]
    T --> Q{"全部有回显?"}
    Q -->|是| OK["出报告 + 规范备份"]
    Q -->|否| NG["FAIL 单列<br/>原始回显保留"]
    style Q fill:#e0f2fe,stroke:#0284c7
    style OK fill:#dcfce7,stroke:#16a34a
    style NG fill:#fee2e2,stroke:#dc2626
```

![06 覆盖范围](https://img.shields.io/badge/-06_覆盖范围-059669?style=flat-square)

### 📚 覆盖范围

从二层转发到 IPv6 双栈，从配置到排障，覆盖 RS 主线：

| 层次 | 主题 |
|:---|:---|
| 二层 | VLAN / Trunk / Hybrid、链路聚合、MSTP、端口安全、BPDU 防护 |
| 三层 | 静态路由、单臂路由、SVI、DHCP 与中继、VRRP |
| 路由 | OSPF（单区 / 多区 / 虚连接 / 认证）、IS-IS、BGP、路由策略、PBR |
| 安全与出口 | ACL、NAT（静态 / 动态 / NAPT / NAT Server）、AAA、端口隔离 |
| 广域与 IPv6 | PPP、PPPoE、IPv6 地址与路由、OSPFv3、DHCPv6 |
| 排障 | 邻居不建立、路由不优、VLAN 不通、聚合不齐、VRRP 双主 |

配一套 183 份资料蒸馏的知识库：`references/knowledge/` 八个分卷，实验前查机制、实验中查命令、实验后查排障，不用翻 PDF。

> 命令以 Comware V7 为准；版本差异较大处，统一标注「以设备 `?` 实测为准」。

![07 目录结构](https://img.shields.io/badge/-07_目录结构-64748b?style=flat-square)

### 📁 目录结构

日常只会碰两个地方：**双击 `webui/HCL-Launcher.bat`**，和**改 `scripts/lab_config.json`**。其余目录是给 AI 和排障用的。

```
h3c-skill/
├── SKILL.md                      # 技能主文档：铁律 / 硬规则 / 六步主线 / 强制性清单
├── README.md                     # 本文件
├── LICENSE                       # 署名-非商用-可二开
├── THIRD_PARTY_NOTICE.md         # 第三方资料出处
├── CHANGELOG.md
├── webui/                        # 项目索引 UI（你每天要点的入口）
│   ├── HCL-Launcher.bat          # 双击它
│   ├── hcl_launcher_ui.py
│   └── README.md
├── scripts/                      # 工具链（仅 python 标准库）
│   ├── hcl_doctor.py             # 环境体检
│   ├── topo_gen.py               # 生成 HCL 工程
│   ├── hcl_launch.py             # 启动 / 建快捷方式
│   ├── connect.py                # 连接（含唤醒、翻页）
│   ├── probe_devices.py          # 认设备
│   ├── deploy.py                 # 批量下发
│   ├── verify.py                 # 验证取证
│   ├── backup_config.py          # 规范命名备份
│   ├── pack_skill.py             # 整包打包 + 校验
│   ├── h3c_skill_check.py        # 一键自检
│   └── lab_config.example.json   # 配置模板
├── references/                   # 理论依据
│   ├── 01~05                     # 工作流 / 路径 / 工程格式 / Telnet / 极限准则
│   ├── 06-RS知识库.md            # 主题检索总索引
│   ├── 07-完整工作流程与强制性清单.md
│   └── knowledge/                # 8 个蒸馏分卷
└── troubleshooting/              # 实战排错留档
```

![08 使用条件](https://img.shields.io/badge/-08_使用条件-0891b2?style=flat-square)

### ✅ 使用条件

| 条件 | 必需/可选 | 说明 |
| --- | :---: | --- |
| Python 3 | 🔴 **必需** | 脚本仅用标准库（socket / json / subprocess），无需 pip |
| HCL + VirtualBox | 🔴 **必需** | 模拟器与工程载入的前提 |
| 设备镜像（.vdi） | 🔴 **必需** | 首次实验需在 HCL 里导入 |
| 落盘目录 | 🔴 **必需** | 工程与配置保存位置，首次必须指定 |
| 终端（Xshell / CRT / PuTTY…） | 🟡 可选 | 仅用于旁观过程；没有也能跑，会打印 telnet 命令清单 |

![09 快速开始](https://img.shields.io/badge/-09_快速开始-16a34a?style=flat-square)

### 🚀 快速开始

> [!NOTE]
> 把整个 `h3c-skill/` 放进 skill 目录即可——**无需 `pip install`，也不需要改任何路径**。

- 用户级：`~/.workbuddy/skills/h3c-skill/`
- 项目级：`<你的项目>/.workbuddy/skills/h3c-skill/`

```bash
# 0) 环境体检：HCL / VBox / 终端 / 工程目录 / 镜像清单
python scripts/hcl_doctor.py --json

# 1) 生成工程到指定目录
python scripts/topo_gen.py generate --topo topo.json --projects-dir "<你的目录>"

# 2) 建桌面唯一入口（会改桌面，需同意）
python webui/hcl_launcher_ui.py --install
#    之后：双击 HCL-Launcher.bat → 点项目 → 手工开机

# 3) 开机完成后：扫端口 + 认设备
python scripts/connect.py scan --host 127.0.0.1 --start 30001 --end 30030
python scripts/probe_devices.py --host 127.0.0.1 --ports 30001,30002

# 4) 空跑 → 下发 → 验证 → 备份
python scripts/deploy.py --dry-run --config lab_config.json
python scripts/deploy.py --config lab_config.json
python scripts/verify.py --config lab_config.json
python scripts/backup_config.py --config lab_config.json

# 5) 交付前自检
python scripts/h3c_skill_check.py
```

脚本只是它手里的工具。不想记命令，把需求说清楚，Agent 会按六步主线走完。

![10 实测踩坑](https://img.shields.io/badge/-10_实测踩坑-dc2626?style=flat-square)

### 🔬 实测踩坑

下面每一条都是在本机真实撞过、并且已经写进代码或文档的：

| 现象 | 处理 |
|:---|:---|
| 设备 telnet 在 `30001+` | 每次重扫，不硬编码；旧版本可能在 `2000` 段 |
| 首次开机卡自动配置向导 | `connect.py` 内置「回车 + `Ctrl+C` + 回车」唤醒 |
| `screen-length 0 temporary` 报 `Unrecognized` | 该镜像不支持，已从验证计划剔除；改由自动翻页保证回显完整 |
| `tracert` 每跳全 `*` | 不是模拟器缺陷：默认不发 ICMP TTL 超时 / 不可达。逐台开 `ip ttl-expires` + `ip unreachables` 后恢复，已入默认基线 |
| S5820V2 的 0 号口是管理口 | `topo_gen.py` 自动跳过，业务口从 `GE1/0/1` 起 |
| MSR36-20 子接口不支持 `dhcp select interface` | 单臂路由用全局地址池 + `dhcp select server` |
| agent 会话启动的 HCL 无常驻 GUI | 改为从桌面双击启动；`WinError 10061 连 16500` 是正常日志，不是故障 |

> [!WARNING]
> `tracert` 每跳全是 `*`，不是模拟器坏了。Comware 默认不发 ICMP TTL 超时和不可达，每条命令补上 `ip ttl-expires enable` 与 `ip unreachables enable` 就恢复——这两条现在是默认基线。

![11 边界与不适用](https://img.shields.io/badge/-11_边界与不适用-ea580c?style=flat-square)

### 🚧 边界与不适用

- ✅ **适用**：HCL 模拟器实验、Comware V7 配置与验证、教学 / 实训排障、H3C 认证备考。
- ❌ **不适用**：设备自动开机、跨厂商命令翻译、真实物理设备带外管理、生产环境直接下发。

> [!CAUTION]
> 设备开机一律人工。本工具不提供、不承诺、不尝试任何形式的设备自动开机。面向模拟器实验与学习；上真机前请自行评估风险并先行备份。

![12 版权与许可](https://img.shields.io/badge/-12_版权与许可-2563eb?style=flat-square)

### 📜 版权与许可

**作者**：白虬髯（Bai Qiuran）· GitHub [@baiqiuran520](https://github.com/baiqiuran520) · B 站 [白虬髯](https://space.bilibili.com/668295086)

本作品采用 **署名-非商业性使用-允许二开** 许可（全文见 [LICENSE](./LICENSE)）：

| | 说明 |
|:---:|:---|
| ✅ **可以** | 免费用于学习、教学、个人实验、内部实训等**非商业**用途；可修改、二次开发、打包分发 |
| ⛔ **禁止商用** | 未经书面授权，不得出售、出租、付费分发、商业培训或捆绑进收费产品 |
| 🔗 **二创必须署名** | 任何衍生 / 再分发须显著保留：作者「白虬髯（Bai Qiuran）」、原名称「H3C 路由交换实验 Skill」、原仓库链接与本许可声明 |
| 🔒 **延续本协议** | 衍生作品须沿用本协议，不得去除约束后再分发 |
| 📚 **第三方资料** | 知识库蒸馏自 dengfm 实验库、本地手册、H3C 官方教材，版权归原作者 / 机构 |

> 本作品「按现状」提供，作者不对其正确性与适用性作任何担保。
> 对真实生产设备执行配置前，请务必评估风险并做好备份。商业使用请联系作者另行授权。

![13 版本说明](https://img.shields.io/badge/-13_版本说明-6b7280?style=flat-square)

### 🏷️ 版本说明

| 版本 | 说明 |
| --- | --- |
| **v1.1** | 公开版本：Web UI 独立 `webui/`、整包分发、通用路径、规范备份、追踪基线、强制性清单、双语与完整许可 |
| **v1.0** | 内部迭代：工程生成 / 端口发现 / 批量配置 / 验证闭环打通 |

> `SKILL.md` 仍在持续迭代，硬规则与自检项随实战补充；版本号以 Release 为准。

---

## <a id="-english"></a>🇬🇧 English

![01 What is this](https://img.shields.io/badge/-01_What_is_this-0e7490?style=flat-square)

### 📌 What is this

A skill package that drives **H3C Cloud Lab (HCL)** through routing and switching labs. The devices are **Comware V7** MSR routers and S-series switches running inside a local simulator.

It bundles everything a lab needs — **methodology, technical references and runnable scripts** — into one loop:
**read the requirement → generate the project → load → power on → configure → verify → back up**.

> [!IMPORTANT]
> In between sits one manual gate: **powering on devices**. That is not a missing feature — starting devices inside the simulator is the experimenter's job.

Here is the whole loop — every step is scripted except the amber one:

```mermaid
flowchart LR
    A["Read requirement<br/>check conflicts · state limits"] --> B["Build project<br/>.net / project.json / cfg"]
    B --> C["Load into HCL<br/>click a card in Web UI"]
    C --> D["Power on devices<br/>the only manual gate"]
    D --> E["Scan ports<br/>30001+ · match sysname"]
    E --> F["Push config<br/>per-line echo → save force"]
    F --> G["Four-layer evidence<br/>+ bidirectional tests"]
    G --> H["Standard backup<br/>timestamped .backup.cfg"]
    style D fill:#fef3c7,stroke:#f59e0b,stroke-width:2px,color:#92400e
```

![02 What problem](https://img.shields.io/badge/-02_What_problem_does_it_solve-e11d48?style=flat-square)

### 💥 What problem does it solve

HCL labs rarely fail because a command is wrong. They fail because nobody owns these:

- **The AI grabs the power switch.** A script boots the devices too; the GUI never persists, the devices are not actually up, and you are told "it's open". Here, power-on is **always manual** — the AI only opens the simulator, loads the project and attaches to the console.
- **Every parameter triggers a prompt.** Ten confirmations later you have forgotten the lab. Here, anything with a unique derivable default is **executed directly**; only target directory, desktop entry and real conflicts are asked.
- **Verification only runs what passes.** `display ospf peer` shows Full and the report says "all good", while the empty `tracert` quietly disappears. Here, four protocol layers are fully expanded and failures are **listed, never deleted**.
- **Moving the folder breaks everything.** Paths are derived at runtime, so the package runs from any drive and any user.

![03 Highlight](https://img.shields.io/badge/-03_Highlight-f59e0b?style=flat-square)

### ✨ Highlight

> Give it a topology description and a target directory —

| Stage | Automated |
|:---:|:---|
| 🏗️ Build | `topo.json` → `.net` + `project.json` + `DeviceConfig/*.cfg`; newest image within the same model family |
| 🖥️ Index & load | Web UI scans every local `.net`; click a card to load |
| 🔌 Port mapping | Scan `30001+` by PID, identify devices by sysname — no manual mapping |
| ⚙️ Push config | dry-run → line-by-line push with echo → `save force` |
| ✅ Staged verify | Peer / interface / LSDB / routing tables + bidirectional `ping` / `tracert` |
| 💾 Standard backup | `<device>配置文件-YYYYMM-HHMMSS.backup.cfg` |

> [!TIP]
> **You do exactly three things: give a directory, click "open project", power on devices by hand.**

![04 Manual vs](https://img.shields.io/badge/-04_Manual_vs_this_skill-7c3aed?style=flat-square)

### 🆚 Manual vs. this skill

For the same two-router OSPF lab, here is where the work differs:

| Step | By hand | With this skill |
|:---|:---|:---|
| Build topology | Drag, link, rename, pick an image — 10+ minutes | Write `topo.json`, script generates in seconds |
| Find a project | Browse folders / recent list | Web index, search and open |
| Map ports | Telnet each port, guess from the prompt | Auto-identify by sysname, print the map |
| Push config | Device by device, line by line | Batch push with per-line echo |
| Judge success | One `ping` and call it done | Four protocol layers + bidirectional tests |
| Back up | Copy manually, name it whatever | Standard naming, timestamp prevents overwrite |

![05 How a lab runs](https://img.shields.io/badge/-05_How_a_lab_runs-0284c7?style=flat-square)

### 🧭 How a lab runs

A two-router OSPF lab, end to end. First, who does what:

```mermaid
flowchart TD
    A["① AI reads the requirement<br/>checks conflicts · states limits"]
    subgraph YOU["the middle four steps are yours"]
        B["② give a target directory"]
        C["③ double-click bat → Web UI → click project"]
        D["④ power on devices"]
    end
    subgraph BOT["the last two come back to AI"]
        E["⑤ scan ports · push line by line · save force"]
        F["⑥ display evidence · connectivity · backup · self-check"]
    end
    A --> B --> C --> D --> E --> F
    style D fill:#fef3c7,stroke:#f59e0b,stroke-width:2px,color:#92400e
```

| Step | Who | What |
|:---:|:---:|:---|
| ① | AI | Read requirements, check conflicts, state boundaries first |
| ② | You | Give a target directory |
| ③ | You | Double-click `bat` → Web UI → click the project |
| ④ | You | **Power on devices**, then tell the AI |
| ⑤ | AI | Scan ports → push line by line → `save force` |
| ⑥ | AI | `display` evidence + connectivity tests + standard backup + self-check |

> Project generation takes seconds, 14 lines per device get pushed, 6 verification commands run, and two timestamped `.backup.cfg` files come out.

"It finished" is not "it worked". Evidence is collected in a fixed six-layer chain:

```mermaid
flowchart TD
    S["config pushed"] --> L1["① peers<br/>display ospf peer verbose"]
    L1 --> L2["② interfaces<br/>display ospf interface"]
    L2 --> L3["③ LSDB<br/>display ospf lsdb"]
    L3 --> L4["④ routing table<br/>display ospf routing"]
    L4 --> P["⑤ bidirectional ping -a"]
    P --> T["⑥ bidirectional tracert -a"]
    T --> Q{"every hop echoes?"}
    Q -->|yes| OK["report + standard backup"]
    Q -->|no| NG["FAIL listed separately<br/>raw output kept"]
    style Q fill:#e0f2fe,stroke:#0284c7
    style OK fill:#dcfce7,stroke:#16a34a
    style NG fill:#fee2e2,stroke:#dc2626
```

![06 Coverage](https://img.shields.io/badge/-06_Coverage-059669?style=flat-square)

### 📚 Coverage

| Layer | Topics |
|:---|:---|
| L2 | VLAN / Trunk / Hybrid, link aggregation, MSTP, port security, BPDU guard |
| L3 | Static routing, router-on-a-stick, SVI, DHCP & relay, VRRP |
| Routing | OSPF (single/multi-area, virtual link, auth), IS-IS, BGP, route policy, PBR |
| Security & edge | ACL, NAT (static / dynamic / NAPT / NAT Server), AAA, port isolation |
| WAN & IPv6 | PPP, PPPoE, IPv6 addressing & routing, OSPFv3, DHCPv6 |
| Troubleshooting | Peers not forming, suboptimal routes, VLAN unreachable, aggregation mismatch, VRRP dual-master |

A knowledge base distilled from 183 sources lives in `references/knowledge/` — eight volumes for mechanism, commands and troubleshooting, no PDF digging.

> Commands follow Comware V7; where versions differ, docs say "verify with `?` on the device".

![07 Structure](https://img.shields.io/badge/-07_Directory_structure-64748b?style=flat-square)

### 📁 Directory structure

Day to day you only touch two things: **double-click `webui/HCL-Launcher.bat`**, and **edit `scripts/lab_config.json`**. Everything else serves the AI and troubleshooting.

```
h3c-skill/
├── SKILL.md                      # Main skill doc: iron rules / hard rules / six steps / mandatory checklist
├── README.md                     # This file
├── LICENSE
├── THIRD_PARTY_NOTICE.md
├── CHANGELOG.md
├── webui/                        # Project index UI (your daily entry point)
│   ├── HCL-Launcher.bat
│   ├── hcl_launcher_ui.py
│   └── README.md
├── scripts/                      # Toolchain (Python stdlib only)
│   ├── hcl_doctor.py             # Environment check
│   ├── topo_gen.py               # Generate HCL project
│   ├── hcl_launch.py             # Launch / shortcut
│   ├── connect.py                # Connect (wake-up, paging)
│   ├── probe_devices.py          # Identify devices
│   ├── deploy.py                 # Batch push
│   ├── verify.py                 # Verification evidence
│   ├── backup_config.py          # Standard-named backup
│   ├── pack_skill.py             # Package + verify
│   ├── h3c_skill_check.py        # Self-check
│   └── lab_config.example.json
├── references/
│   ├── 01~05                     # Workflow / paths / project format / telnet / limits
│   ├── 06-RS知识库.md            # Topic index
│   ├── 07-完整工作流程与强制性清单.md
│   └── knowledge/                # 8 distilled volumes
└── troubleshooting/
```

![08 Requirements](https://img.shields.io/badge/-08_Requirements-0891b2?style=flat-square)

### ✅ Requirements

| Requirement | Required/Optional | Notes |
| --- | :---: | --- |
| Python 3 | 🔴 **Required** | Stdlib only (socket / json / subprocess); no pip |
| HCL + VirtualBox | 🔴 **Required** | Base for the simulator and project loading |
| Device images (.vdi) | 🔴 **Required** | Import into HCL before the first lab |
| Target directory | 🔴 **Required** | Where projects and configs live; asked once |
| Terminal (Xshell / CRT / PuTTY…) | 🟡 Optional | Only for watching; without it a telnet command list is printed |

![09 Quick start](https://img.shields.io/badge/-09_Quick_start-16a34a?style=flat-square)

### 🚀 Quick start

> [!NOTE]
> Drop `h3c-skill/` into a skill directory — **no `pip install`, no path edits needed**.

- User-level: `~/.workbuddy/skills/h3c-skill/`
- Project-level: `<your-project>/.workbuddy/skills/h3c-skill/`

```bash
# 0) Environment check
python scripts/hcl_doctor.py --json

# 1) Generate the project into your directory
python scripts/topo_gen.py generate --topo topo.json --projects-dir "<dir>"

# 2) Create the single desktop entry (needs consent)
python webui/hcl_launcher_ui.py --install
#    Then: double-click HCL-Launcher.bat → pick project → power on devices by hand

# 3) After power-on: scan ports and identify devices
python scripts/connect.py scan --host 127.0.0.1 --start 30001 --end 30030
python scripts/probe_devices.py --host 127.0.0.1 --ports 30001,30002

# 4) Dry-run → push → verify → back up
python scripts/deploy.py --dry-run --config lab_config.json
python scripts/deploy.py --config lab_config.json
python scripts/verify.py --config lab_config.json
python scripts/backup_config.py --config lab_config.json

# 5) Self-check before delivery
python scripts/h3c_skill_check.py
```

The scripts are just tools the agent holds. Describe the requirement and it walks the six steps for you.

![10 Field notes](https://img.shields.io/badge/-10_Field_notes-dc2626?style=flat-square)

### 🔬 Field notes

Every item below was hit for real on this machine and has been written into the code or docs:

| Symptom | Handling |
|:---|:---|
| Device telnet ports at `30001+` | Rescan every run; older versions may use `2000+` |
| First boot hangs on the auto-config wizard | `connect.py` sends Enter + `Ctrl+C` + Enter |
| `screen-length 0 temporary` → `Unrecognized` | Not supported by this image; removed from verify plan, auto-paging instead |
| `tracert` shows `*` on every hop | Not a simulator bug — Comware does not send ICMP TTL-exceeded / unreachable by default. `ip ttl-expires` + `ip unreachables` fixes it; now in the baseline |
| Port 0 on S5820V2 is the management port | `topo_gen.py` skips it; service ports start at `GE1/0/1` |
| MSR36-20 sub-interfaces reject `dhcp select interface` | Use a global pool + `dhcp select server` |
| HCL started from an agent session has no persistent GUI | Launch from the desktop instead; `WinError 10061 on 16500` is a normal log |

> [!WARNING]
> A `tracert` full of `*` is not a broken simulator. Comware does not emit ICMP TTL-exceeded or unreachable by default; adding `ip ttl-expires enable` and `ip unreachables enable` fixes it — both are in the default baseline now.

![11 Scope](https://img.shields.io/badge/-11_Scope-ea580c?style=flat-square)

### 🚧 Scope

- ✅ **Suitable**: HCL simulator labs, Comware V7 configuration and verification, teaching / training troubleshooting, H3C certification prep.
- ❌ **Not suitable**: automatic power-on, cross-vendor command translation, out-of-band management of real devices, direct push to production.

> [!CAUTION]
> Powering on devices is always manual; this tool does not provide, promise or attempt automatic power-on of any kind.

![12 License](https://img.shields.io/badge/-12_Copyright_%26_License-2563eb?style=flat-square)

### 📜 Copyright & License

**Author**: 白虬髯 (Bai Qiuran) · GitHub [@baiqiuran520](https://github.com/baiqiuran520) · Bilibili [白虬髯](https://space.bilibili.com/668295086)

Licensed under **Attribution-NonCommercial, derivatives allowed** (full text in [LICENSE](./LICENSE)):

| | Description |
|:---:|:---|
| ✅ **Allowed** | Free for learning, teaching, personal labs and internal training; modification and redistribution allowed |
| ⛔ **No commercial use** | Without written permission: no selling, renting, paid distribution, paid training or bundling into paid products |
| 🔗 **Attribution required** | Any derivative or redistribution must prominently keep the author "白虬髯 (Bai Qiuran)", the original name, the repository link and this notice |
| 🔒 **Same license** | Derivatives must keep this license; terms may not be stripped |
| 📚 **Third-party material** | Knowledge base distilled from dengfm guides, local manuals and H3C official textbooks |

> Provided "AS IS" without warranty. Back up before touching real devices. Contact the author for commercial licensing.

![13 Versions](https://img.shields.io/badge/-13_Version_notes-6b7280?style=flat-square)

### 🏷️ Version notes

| Version | Notes |
| --- | --- |
| **v1.1** | Public: dedicated `webui/`, packaged distribution, portable paths, standard backups, traceroute baseline, mandatory checklist, bilingual docs and full license |
| **v1.0** | Internal: topology generation / port discovery / batch configuration / verification loop |

---

<div align="center">

**Made with ❤️ by [白虬髯 (Bai Qiuran)](https://github.com/baiqiuran520)** · 署名-非商业性使用 · v1.1

</div>
