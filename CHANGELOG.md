# 更新日志 / Changelog

## v1.1 — 首发（First Release）

H3C 路由交换专栏首次发布。以 H3C Cloud Lab（HCL）为载体，把「生成工程 → 开 UI 点项目 → 手工开机 → 自动配置 → 验证 → 备份」串成一条可复现的链路。

### 新增能力

- **HCL 工程生成**：`topo.json` → `.net` + `project.json` + `DeviceConfig/*.cfg`；镜像版本动态发现，同型号系列内默认取最新，跨系列冲突才询问
- **项目索引 Web UI**（`webui/`）：一个快捷方式 → 浏览器页面 → 全局索引所有 `.net` → 点选即载入；含搜索框、hover 内侧彩色边框、三列主机性能面板、进场动画
- **端口与设备发现**：telnet 端口自动扫描 + `probe_devices.py` 认设备身份
- **配置下发**：dry-run 预演 → 逐条下发 → 自动备份 → `save force`
- **验证与交付**：`display` 逐条取证 + 协议面展开 + 双向 ping/tracert，FAIL 单列
- **规范备份**：`<设备名>配置文件-YYYYMM-HHMMSS.backup.cfg`
- **RS 知识库**：183 份资料蒸馏 8 卷
- **一键自检**：静态 63 项 + 12 个单测
- **整包分发**：`pack_skill.py` 生成 zip，打包后自校验 17 个关键文件

### 边界

- **设备开机一律人工**，工具不提供、不承诺任何形式的自动开机
- 命令层只写 H3C Comware V7，不做跨厂商命令翻译

### 已知限制

- 从自动化会话启动的 HCL 能载入工程，但 GUI 主窗口可能无法常驻；此时手工打开 HCL 即可（见 `troubleshooting/HCL自动启动失败.md`）
- 部分 HCL 镜像不认 `screen-length 0 temporary`；`tracert` 需逐台开 `ip ttl-expires enable` + `ip unreachables enable`（已入默认基线）
