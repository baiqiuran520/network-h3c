<div align="center">

# 🛰️ H3C 路由交换实验 Skill

### H3C Datacom Lab Skill · HCL + Comware V7

**一张拓扑图进去，一份带证据的实验报告出来。**

一个给 AI 用的 H3C 路由交换实验技能包，跑在本机 HCL 模拟器的 Comware V7 设备上：从建工程到出报告，整条链路它来做，只有设备开机那一下留给你。

<br>

<p><a href="https://github.com/baiqiuran520/network-h3c/releases"><img src="https://img.shields.io/badge/Version-v1.1-0e7490?style=for-the-badge&logo=github" alt="Version v1.1"></a> <a href="https://www.h3c.com/cn/Service/Document_Software/Software_Download/Other_Product/H3C_Cloud_Lab/Catalog/HCL/"><img src="https://img.shields.io/badge/HCL-5.10-1d4ed8?style=for-the-badge" alt="HCL 5.10"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/SKILL.md"><img src="https://img.shields.io/badge/Comware-V7-0891b2?style=for-the-badge" alt="Comware V7"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/references/06-RS%E7%9F%A5%E8%AF%86%E5%BA%93.md"><img src="https://img.shields.io/badge/Datacom-RS-7c3aed?style=for-the-badge" alt="Datacom RS"></a> <a href="https://github.com/baiqiuran520/network-h3c/tree/main/scripts"><img src="https://img.shields.io/badge/%E9%9B%B6%E4%BE%9D%E8%B5%96-%E6%A0%87%E5%87%86%E5%BA%93_only-16a34a?style=for-the-badge" alt="零依赖 标准库 only"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/SKILL.md"><img src="https://img.shields.io/badge/%E8%AE%BE%E5%A4%87%E5%BC%80%E6%9C%BA-%E6%B0%B8%E8%BF%9C%E4%BA%BA%E5%B7%A5-f59e0b?style=for-the-badge" alt="设备开机 永远人工"></a> <a href="https://github.com/baiqiuran520/network-h3c/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-%E7%BD%B2%E5%90%8D--%E9%9D%9E%E5%95%86%E7%94%A8--%E5%8F%AF%E4%BA%8C%E5%BC%80-e11d48?style=for-the-badge" alt="License 署名·非商用·可二开"></a></p>

<br>

[**🇨🇳 中文**](#-中文-chinese) · [**🇬🇧 English**](#-english)

</div>

```text
双击 HCL-Launcher.bat   →   点项目卡片，HCL 载入拓扑
手工开机（只有这一步归你）
说一句「开机好了」      →   扫端口 · 下发 · 取证 · 备份，全自动
```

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

![01 这是什么](assets/sec/01-cn.svg)

### 📌 这是什么

一个用于驱动 **H3C Cloud Lab（HCL）** 完成路由交换实验的技能包（Skill）。设备侧是 **Comware V7** 的 MSR 路由器与 S 系列交换机，实验跑在本机模拟器里。

里面装三样东西：一套怎么做的办法、一份查得到的资料、一堆能直接跑的脚本。一次实验从读需求到最后备份，都在这三样里。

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
    F -->     G["四层取证<br/>+ 双向通信测试"]
    G --> H["规范备份<br/>时间戳 .backup.cfg"]
    style D fill:#fef3c7,stroke:#f59e0b,stroke-width:2px,color:#92400e
```

#### 🌱 为什么做这个

最早的动机很俗：想少敲几条命令。但真正让我下决心做这个的，是另一件事——**实验在变难，而我只有一个人。**

RS 这条线是往里长的。一开始是 VLAN、静态路由，十几条命令，一台设备跑完；往后是 OSPF 多区域、IS-IS、BGP、路由策略、IPv6 双栈，一次实验三五台设备、上百条命令、十几屏 `display`。难度不是线性涨的，是叠着涨的——协议之间互相影响，配错一条，现象可能出现在三个跟它毫不相干的地方。

一个人做这种实验，瓶颈很快就不是「不会」，是**精力**。配完 R1 再配 R2，回来已经记不清 R1 那个口是 `trunk` 还是 `hybrid`；盯着 `display ospf lsdb` 找一条对不上的 LSA，眼睛花了也没看出类型错在哪。人连续干两三小时一定开始漏东西，而漏掉的那一处，往往正是关键。

所以我想要的不是一个「帮我敲命令的工具」，是**一个能和我同时开工的助手**：我盯拓扑和思路，它盯下发和回显；我没法同时看三台设备的日志，它可以；我推演到第二层就累了，它可以一轮一轮往回捋，直到把「为什么不通」定位到某一跳、某一条 `undo`。

AI 的精力是无限的——这是它相对人真正压倒性的优势，比「知道得多」重要得多。**我想把这份不知疲倦，用在我会累的地方。**

后来的事是另一回事：它确实不知疲倦，但不知疲倦地犯错。于是有了下面四条，和这个 skill。它的起点不是架构图，是一份越写越长的踩坑记录——做实验做烦了，然后一条条把烦的地方堵上，最后攒成一份能直接交给任何 AI 照做的说明书。

![02 它解决什么问题](assets/sec/02-cn.svg)

### 💥 它解决什么问题

接上一节——那个「让 AI 和我同时开工」的想法，落到具体做法上就是：**让它直接接进整个模拟器。**

不用记 telnet 端口，不用背一屏 `display`，也不用搞懂 `.net` 和 `project.json` 有什么区别。你说「两台路由器跑 OSPF」，它建拓扑、下发、验证、出报告。会做实验的人省掉苦力，不会做的人也有个能问的入口。

这个目标没变。变的是撞出来的问题越来越多，踩坑记录越写越长。下面四条是最先撞上、也最影响结果的，每条都写清当时怎么翻的车、后来怎么堵的：

> 先把话说清：**命令敲错了就是敲错了，那不是这个 skill 要解决的事。** 下面四条全是 AI 接进网络设备之后才长出来的新毛病。

**问题 1｜它把「打开」当成「启动」**

HCL 里的设备是 VirtualBox 虚拟机，点开工程只是把拓扑画出来，设备还得一台台手工开机。AI 没有眼睛，看不见那扇黑窗口还停在 `Press ENTER to get started`；它只知道自己执行过「打开 HCL、载入工程」，于是回你「设备已就绪」。你扭头一看，两台都是黑的，它已经开始往下发配置了。

**解决**：把开机划成人工闸门，写进铁律——AI 只打开模拟器、载入工程、连上控制台，你说一句「开机好了」它才动。宁可等一句话，也不许它猜设备起没起来。

**问题 2｜它记不住你上一句说过什么**

第一句话你已经讲清了：两台 MSR36、OSPF 1、区域 0、网段 10.1.1.0/24。它还是会一个个问：落盘哪个目录？拓扑文件叫什么？进程号多少？router-id 用啥？区域号是 0 吗？看着像复核，其实是它没把上一句当成约束。问到第八个，你已经忘了今晚想验证什么。

**解决**：只留三类问题值得问——落盘目录、要不要建桌面入口、你的要求和已有工程真冲突。其余凡是能由规则推出唯一值的（镜像取同系列最新、进程号 1、区域 0），直接做，做完在报告里写一句「已按默认值执行」。

**问题 3｜它汇报「跑过了」，不汇报「跑对了」**

`display ospf peer` 是 Full，它就有底气写「实验成功」。`tracert` 出来两屏 `*`，它不提——因为在它的判断里，「命令有输出」就等于「正常」。网络恰好相反：一个 `*` 就是断的，一个邻居没到 Full 就是没通。它不撒谎，它只是没有「什么叫不通过」这个概念。

**解决**：验证清单固定六层（邻居 / 接口 / LSDB / 路由表 / 双向 `ping` / 双向 `tracert`），少一层不算完；任何一项没回显就单列 FAIL，原始回显原样附在后面；不许删项换全绿。

**问题 4｜它照抄别人机器上的路径**

文档里写 `D:\h3c\HCL`，你的 HCL 装在 `E:\tools\HCL`，脚本第一行就报「路径不存在」。AI 没有「这是另一台机器」的概念，它只看见文档里那串字符，就照着拼。

**解决**：路径全部运行时推导——从脚本自身位置反推，再去 PATH 和注册表里找 HCL。换盘、换用户名、换系统语言，一个字都不用改。

**四条堵完，才真的能「同时开工」。** 分工是这样的：它负责下发、轮询、翻十几屏回显，不知疲倦；你负责看拓扑、判断思路、决定下一步往哪查。它不许做的那四件事，恰好也是人最容易大意的地方——后面每一节，基本都在给这四条边界补证据。

![03 核心亮点](assets/sec/03-cn.svg)

### ✨ 核心亮点

六个阶段不是功能罗列，是上面四条边界的具体落法——每一格都能对回一个坑：

| 阶段 | 自动完成 | 堵的是哪条 |
|:---:|:---|:---:|
| 🏗️ 生成工程 | `topo.json` → `.net` + `project.json` + `DeviceConfig/*.cfg`，镜像在同型号系列内自动取最新 | 问题 4 |
| 🖥️ 索引载入 | Web UI 全局扫本机 `.net`，点卡片即载入，不用记路径 | 问题 2 |
| 🔌 端口识别 | 按 PID 扫 `30001+`，再用 sysname 认设备，免手动对端口 | 问题 1 |
| ⚙️ 批量下发 | dry-run 预演 → 逐条下发并回收显 → `save force` | 问题 2 |
| ✅ 分阶段验证 | 邻居 / 接口 / LSDB / 路由四层 + 双向 `ping` / `tracert` | 问题 3 |
| 💾 规范备份 | `<设备名>配置文件-YYYYMM-HHMMSS.backup.cfg` | 问题 3 |

所以它交付的不是一句「已完成」，是**一份能逐条复核的报告 + 两台设备的配置备份**。报告里每条命令的回显都在，任何一条没通过都写明白卡在哪。

> [!TIP]
> **你只做三件事：给一个目录、点一次「打开工程」、手工把设备开机。**

![04 和你手动做的区别](assets/sec/04-cn.svg)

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

省下来的其实不是敲键盘的时间——二十行配置手动敲也就几分钟。省的是**等**和**核对**：等设备起、等邻居 Full、等一屏 `display` 刷完，以及做完之后反复怀疑「刚才那条到底生效没有」。

手动做的时候这些活全靠你的注意力；用它的时候，注意力只花在一处：设备开机那一下，和最后看报告。

![05 一次实验怎么跑](assets/sec/05-cn.svg)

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

![06 覆盖范围](assets/sec/06-cn.svg)

### 📚 覆盖范围

之所以把范围列这么细，是因为它不只用来敲配置——你报一个主题，它得知道该查哪份分卷、该敲哪几条命令、验证时该看哪几个字段。范围之外的题，它会直接说「这个我不覆盖」，而不是编一套出来。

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

![07 目录结构](assets/sec/07-cn.svg)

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

三个入口对应三个时刻：双击 `bat` 是**开工**；改 `lab_config.json` 是**换实验内容**；翻 `troubleshooting/` 是**出事的时候**——那里一个技术点一份文档，记着实际撞过的现象、原因和处置，同一个坑不用踩第二遍。

`references/` 是理论依据，`scripts/` 是工具，这两块你不用背；AI 用到时会自己去读。

![08 使用条件](assets/sec/08-cn.svg)

### ✅ 使用条件

跑之前先确认这几样在不在。缺哪一样，它都会停在对应那一步把话说清，不会硬着头皮往下做、最后给你一份假报告：

| 条件 | 必需/可选 | 缺了会怎样 |
| --- | :---: | --- |
| Python 3 | 🔴 **必需** | 所有脚本都是 `.py`，第 0 步体检就过不去；只用标准库，不必 `pip` |
| HCL + VirtualBox | 🔴 **必需** | 拓扑文件能生成，但载不进模拟器，卡在「载入」 |
| 设备镜像（.vdi） | 🔴 **必需** | 工程能建，设备起不来，卡在开机 |
| 落盘目录 | 🔴 **必需** | 工程不知道往哪写，第一次会停下来问你 |
| 终端（Xshell / CRT / PuTTY…） | 🟡 可选 | 没有也能跑，只是你看不到过程，只能等报告；它会打印 telnet 命令清单供你旁观 |

![09 快速开始](assets/sec/09-cn.svg)

### 🚀 快速开始

> [!NOTE]
> 把整个 `h3c-skill/` 放进 skill 目录即可——**无需 `pip install`，也不需要改任何路径**。

- 用户级：`~/.workbuddy/skills/h3c-skill/`
- 项目级：`<你的项目>/.workbuddy/skills/h3c-skill/`

下面几步**顺序不能反**：先体检、再建工程、最后才下发。每一步都能单独重跑，某一步挂了不会污染下一步——这是刻意留的，方便你卡住时只重来那一段。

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

![10 实测踩坑](assets/sec/10-cn.svg)

### 🔬 实测踩坑

下面每一条都是在本机真实撞过、并且已经写进代码或文档的。表格按「你看到什么 → 真实原因 → 最后怎么处理」写，顺序基本就是当时撞上的顺序：

| 你看到的现象 | 真实原因 | 处理 |
|:---|:---|:---|
| telnet 连不上，端口号对不上 | 设备端口在 `30001+` 动态分配，旧版本还可能落在 `2000` 段 | 每次重扫，不硬编码端口 |
| 连上却一直不出提示符 | 首次开机停在自动配置向导，等你敲 `Y` | `connect.py` 内置「回车 + `Ctrl+C` + 回车」唤醒 |
| `screen-length 0 temporary` 报 `Unrecognized` | 这个镜像不支持该命令 | 已从验证计划剔除，改由自动翻页保证回显完整 |
| `tracert` 每跳全 `*` | 不是模拟器缺陷：Comware 默认不发 ICMP TTL 超时 / 不可达 | 逐台开 `ip ttl-expires` + `ip unreachables`，已入默认基线 |
| 业务口从 `GE1/0/0` 起，配置全错位 | S5820V2 的 0 号口是管理口，不参与转发 | `topo_gen.py` 自动跳过，业务口从 `GE1/0/1` 起 |
| 子接口配了 `dhcp select interface` 不生效 | MSR36-20 子接口不支持该写法 | 单臂路由改用全局地址池 + `dhcp select server` |
| 脚本打开的 HCL 窗口闪一下就没了 | agent 会话拉起的 GUI 无常驻父进程，会被回收 | 改为从桌面双击启动；`WinError 10061 连 16500` 是正常日志，不是故障 |

> [!WARNING]
> `tracert` 每跳全是 `*`，不是模拟器坏了。Comware 默认不发 ICMP TTL 超时和不可达，每条命令补上 `ip ttl-expires enable` 与 `ip unreachables enable` 就恢复——这两条现在是默认基线。

![11 边界与不适用](assets/sec/11-cn.svg)

### 🚧 边界与不适用

三条原则，比功能清单更能说明它是什么：

- **证据优先于结论** —— 没回显的就算 FAIL，不允许删项换全绿。
- **人工闸门只有一个** —— 设备开机永远归你，其余全部交给脚本。
- **可迁移优先于可配置** —— 路径运行时推导，换盘、换用户名都能直接跑。

适用边界：

- ✅ **适用**：HCL 模拟器实验、Comware V7 配置与验证、教学 / 实训排障、H3C 认证备考。
- ❌ **不适用**：设备自动开机、跨厂商命令翻译、真实物理设备带外管理、生产环境直接下发。

> [!CAUTION]
> 设备开机一律人工。本工具不提供、不承诺、不尝试任何形式的设备自动开机。面向模拟器实验与学习；上真机前请自行评估风险并先行备份。

反过来说：**如果它哪次越过了这三条线**——自己把设备开了、把没通过的项从报告里删了、脚本里又冒出写死的盘符——那不是「特性」，是 bug，可以直接提 issue。

![12 版权与许可](assets/sec/12-cn.svg)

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

![13 版本说明](assets/sec/13-cn.svg)

### 🏷️ 版本说明

| 版本 | 说明 |
| --- | --- |
| **v1.1** | 公开版本：Web UI 独立 `webui/`、整包分发、通用路径、规范备份、追踪基线、强制性清单、双语与完整许可 |
| **v1.0** | 内部迭代：工程生成 / 端口发现 / 批量配置 / 验证闭环打通 |

> `SKILL.md` 仍在持续迭代，硬规则与自检项随实战补充；版本号以 Release 为准。

---

## <a id="-english"></a>🇬🇧 English

![01 What is this](assets/sec/01-en.svg)

### 📌 What is this

A skill package that drives **H3C Cloud Lab (HCL)** through routing and switching labs. The devices are **Comware V7** MSR routers and S-series switches running inside a local simulator.

It ships three things: a way to run the lab, references you can look things up in, and scripts you can just run. One lab, from reading the requirement to the final backup, lives inside those three.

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

#### Why this exists

The earliest motive was cheap: I wanted to type fewer commands. But what actually made me commit to this was something else — **the labs keep getting harder, and there is only one of me.**

Datacom grows inward. It starts with VLANs and static routes: a dozen commands, one device, done. Then it becomes multi-area OSPF, IS-IS, BGP, route policy, IPv6 dual stack — three to five devices, a hundred-plus lines, a dozen screens of `display` per lab. The difficulty is not linear, it compounds: protocols interfere with each other, one wrong line shows up in three places that have nothing to do with it.

Working alone, the bottleneck stops being "I don't know it" and becomes **stamina**. Configure R1, come back to R2, and you can no longer remember whether that port on R1 was `trunk` or `hybrid`. Stare at `display ospf lsdb` hunting for one mismatched LSA until your eyes blur and you still haven't found which type is wrong. After two or three hours a person starts missing things — and the one thing you miss is usually the one that matters.

So what I wanted was not "a tool that types commands for me". It was **an assistant that can work at the same time as me**: I watch the topology and the reasoning, it watches the push and the echoes. I cannot read three device logs at once; it can. I get tired after two layers of deduction; it can walk the chain back round after round until "why it doesn't pass" is pinned to one hop, one `undo`.

An AI's energy is unlimited — that is its one genuinely overwhelming advantage over a person, far more important than "knowing more". **I wanted that tirelessness applied exactly where I get tired.**

What happened next was a different story: it is tireless, and it makes mistakes tirelessly. Hence the four sections below, and hence this skill. It did not start as an architecture; it started as a growing list of things that had burned me — I got tired of the same friction and closed it off one item at a time, until it became a manual any agent can follow.

![02 What problem does it solve](assets/sec/02-en.svg)

### 💥 What problem does it solve

To continue from the previous section — "let the AI work alongside me" lands, concretely, on this: **wire it straight into the whole simulator.**

No telnet ports to remember, no screen of `display` to read, no need to know what a `.net` or a `project.json` is. You say "two routers, OSPF", and it builds, pushes, verifies, reports. People who already know the lab lose the grunt work; people who don't get an entry point they can ask.

That goal hasn't changed. What changed is the list of things that broke along the way. These four hit first and hurt the results most — each with what actually went wrong, and what closed it:

> To be clear: **a mistyped command is a mistyped command — that is not what this skill is for.** All four below are new failure modes that only appear once an AI is wired into network devices.

**Problem 1 — it treats "opened" as "booted"**

Devices in HCL are VirtualBox VMs. Loading a project only draws the topology — every device still has to be powered on by hand. The model has no eyes; it cannot see the black console still sitting at `Press ENTER to get started`. All it knows is that it ran "open HCL, load project", so it reports "devices ready". You look over: both are dark, and it has already started pushing configuration.

**Fix** — power-on became a hard manual gate. The AI opens the simulator, loads the project and attaches to the console; it moves only after you say the devices are up. Better to wait for one sentence than to let it guess whether a device booted.

**Problem 2 — it forgets what you said one sentence ago**

Your first message said everything: two MSR36s, OSPF 1, area 0, 10.1.1.0/24. It still asks — which directory? what is the topology file called? process ID? router-id? area 0, right? It looks like diligence; it is actually failing to treat your sentence as a constraint. By the eighth question you have forgotten what you wanted to verify.

**Fix** — only three things are worth asking: the target directory, whether to create a desktop entry, and a genuine conflict with an existing project. Anything with a unique derivable value (newest image in the model family, process 1, area 0) is executed directly, with a line in the report saying "ran with defaults".

**Problem 3 — it reports "it ran", not "it passed"**

`display ospf peer` shows Full, so it has the confidence to write "lab succeeded". `tracert` returns two screens of `*` and it never mentions them — because in its judgement "the command produced output" equals "normal". Networks are the opposite: one `*` means broken, one neighbor not at Full means no adjacency. It isn't lying; it has no concept of "this is a failure".

**Fix** — the verification checklist is fixed at six layers (peer / interface / LSDB / routing table / bidirectional `ping` / bidirectional `tracert`). Anything short of that is not done. Anything without echo is listed as FAIL with raw output attached, and no item may be deleted to make a report green.

**Problem 4 — it copies paths off someone else's machine**

The doc says `D:\h3c\HCL`; your HCL lives in `E:\tools\HCL`; the script dies on line one. The model has no notion of "another machine" — it sees a string and pastes it.

**Fix** — every path is derived at runtime: resolved from the script's own location, then looked up in PATH and the registry. Any drive, any username, any system language, not one character to edit.

**With those four closed, working in parallel actually works.** The split is: it pushes, polls, and scrolls through a dozen screens of echo without tiring; you watch the topology, judge the reasoning, and decide where to look next. And the four things it is forbidden to do happen to be the four places a person gets careless — most of what follows is evidence for those boundaries.

![03 Highlight](assets/sec/03-en.svg)

### ✨ Highlight

These six stages are not a feature list — they are how the four boundaries above are actually enforced. Every row maps back to one of them:

| Stage | Automated | Closes |
|:---:|:---|:---:|
| 🏗️ Build | `topo.json` → `.net` + `project.json` + `DeviceConfig/*.cfg`; newest image within the same model family | Problem 4 |
| 🖥️ Index & load | Web UI scans every local `.net`; click a card to load | Problem 2 |
| 🔌 Port mapping | Scan `30001+` by PID, identify devices by sysname — no manual mapping | Problem 1 |
| ⚙️ Push config | dry-run → line-by-line push with echo → `save force` | Problem 2 |
| ✅ Staged verify | Peer / interface / LSDB / routing tables + bidirectional `ping` / `tracert` | Problem 3 |
| 💾 Standard backup | `<device>配置文件-YYYYMM-HHMMSS.backup.cfg` | Problem 3 |

So what it delivers is not the word "done" — it is **a line-by-line reviewable report plus two device config backups**. Every command echo is in there, and whatever failed says exactly where it stopped.

> [!TIP]
> **You do exactly three things: give a directory, click "open project", power on devices by hand.**

![04 Manual vs. this skill](assets/sec/04-en.svg)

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

What you save is not typing time — twenty lines take a few minutes by hand. What you save is **waiting** and **double-checking**: waiting for devices to boot, for neighbors to reach Full, for a `display` screen to finish; and then re-verifying whether that last command actually took effect.

By hand, all of that runs on your attention. With this skill, your attention goes to exactly two places: the power-on, and reading the report.

![05 How a lab runs](assets/sec/05-en.svg)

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

![06 Coverage](assets/sec/06-en.svg)

### 📚 Coverage

The list is this detailed because the skill isn't only for pushing commands — name a topic and it has to know which volume to consult, which lines to push, and which fields to read back. Outside this range it says "I don't cover that" instead of inventing something.

From L2 forwarding to IPv6 dual stack, configuration through troubleshooting:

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

![07 Directory structure](assets/sec/07-en.svg)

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

Three entries for three moments: double-clicking the `bat` is **starting work**; editing `lab_config.json` is **changing what the lab does**; opening `troubleshooting/` is **when something broke** — one file per topic, recording the symptom, the real cause and the fix, so the same hole isn't fallen into twice.

`references/` holds the theory, `scripts/` holds the tools. You don't need to memorise either — the AI reads them when it needs them.

![08 Requirements](assets/sec/08-en.svg)

### ✅ Requirements

Check these five before starting. If one is missing it stops at the matching step and says so — it never pushes ahead and hands you a report that looks fine:

| Requirement | Required/Optional | What happens without it |
| --- | :---: | --- |
| Python 3 | 🔴 **Required** | Every script is a `.py`; step 0 dies immediately. Stdlib only, no `pip` |
| HCL + VirtualBox | 🔴 **Required** | The topology can be generated but not loaded — stuck at "load" |
| Device images (.vdi) | 🔴 **Required** | The project builds, the devices won't boot — stuck at power-on |
| Target directory | 🔴 **Required** | Nowhere to write the project; it stops and asks once |
| Terminal (Xshell / CRT / PuTTY…) | 🟡 Optional | Runs anyway, you just can't watch; it prints a telnet command list instead |

![09 Quick start](assets/sec/09-en.svg)

### 🚀 Quick start

> [!NOTE]
> Drop `h3c-skill/` into a skill directory — **no `pip install`, no path edits needed**.

- User-level: `~/.workbuddy/skills/h3c-skill/`
- Project-level: `<your-project>/.workbuddy/skills/h3c-skill/`

The order below **cannot be shuffled**: check first, build second, push last. Each step can be re-run on its own, and a failure in one does not contaminate the next — that is deliberate, so a stuck step only costs you that step.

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

![10 Field notes](assets/sec/10-en.svg)

### 🔬 Field notes

Every item below was hit for real on this machine and has been written into the code or docs. Read it as "what you see → why it really happens → what was done":

| What you see | Real cause | Handling |
|:---|:---|:---|
| Telnet won't connect, port numbers don't match | Device ports are assigned dynamically from `30001+`; older builds may use `2000+` | Rescan every run, never hardcode the port |
| Connected but no prompt appears | First boot stops at the auto-config wizard waiting for `Y` | `connect.py` sends Enter + `Ctrl+C` + Enter |
| `screen-length 0 temporary` → `Unrecognized` | This image doesn't support the command | Removed from the verify plan; auto-paging keeps echoes complete |
| `tracert` shows `*` on every hop | Not a simulator bug — Comware does not emit ICMP TTL-exceeded / unreachable by default | Enable `ip ttl-expires` + `ip unreachables` per device; now in the baseline |
| Service ports start at `GE1/0/0`, config lands wrong | Port 0 on the S5820V2 is the management port and doesn't forward | `topo_gen.py` skips it; service ports start at `GE1/0/1` |
| `dhcp select interface` does nothing on a sub-interface | MSR36-20 sub-interfaces reject it | Router-on-a-stick uses a global pool + `dhcp select server` |
| The HCL window flashes and disappears | A GUI launched from an agent session has no persistent parent and gets reaped | Launch from the desktop; `WinError 10061 on 16500` is a normal log |

> [!WARNING]
> A `tracert` full of `*` is not a broken simulator. Comware does not emit ICMP TTL-exceeded or unreachable by default; adding `ip ttl-expires enable` and `ip unreachables enable` fixes it — both are in the default baseline now.

![11 Scope](assets/sec/11-en.svg)

### 🚧 Scope

Three principles explain it better than a feature list:

- **Evidence over claims** — no echo, no pass. Failures are listed, never deleted to make the report green.
- **One manual gate** — powering on is always yours; everything else is scripted.
- **Portable over configurable** — paths are derived at runtime, so it runs from any drive and any username.

Where it fits:

- ✅ **Suitable**: HCL simulator labs, Comware V7 configuration and verification, teaching / training troubleshooting, H3C certification prep.
- ❌ **Not suitable**: automatic power-on, cross-vendor command translation, out-of-band management of real devices, direct push to production.

> [!CAUTION]
> Powering on devices is always manual; this tool does not provide, promise or attempt automatic power-on of any kind.

And conversely: **if it ever crosses one of those three lines** — powers a device on by itself, deletes a failed item from the report, or a hardcoded drive letter reappears in a script — that is a bug, not a feature. Open an issue.

![12 Copyright & License](assets/sec/12-en.svg)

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

![13 Version notes](assets/sec/13-en.svg)

### 🏷️ Version notes

| Version | Notes |
| --- | --- |
| **v1.1** | Public: dedicated `webui/`, packaged distribution, portable paths, standard backups, traceroute baseline, mandatory checklist, bilingual docs and full license |
| **v1.0** | Internal: topology generation / port discovery / batch configuration / verification loop |

---

<div align="center">

**Made with ❤️ by [白虬髯 (Bai Qiuran)](https://github.com/baiqiuran520)** · 署名-非商业性使用 · v1.1

</div>
