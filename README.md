# 项目索引

这里整理我公开维护的系统工程、本地优先 AI 工具链、课程实践，以及自研 AI 形式化验证 Harness 的审计工具与压测产出。每个项目的源码、运行说明与验证边界以对应仓库为准。

## 系统工程、AI 基础设施与原创工具

### [linux-headless-guardian](https://github.com/h1neolzr7f/linux-headless-guardian)

从 24/7 无头 Linux 实战主机提炼脱敏的零第三方依赖高可用自愈套件：双端口反向隧道白名单与 SSRF 防护（拦截回环/内网/云元数据/十六进制与八进制混淆 IP + `Connection: close` 防走私）、纯 stdlib `asyncio` 死节点外科摘除反应器、IFB 对称 CAKE SQM + DSCP EF QoS、zstd zram 与 OOM 免疫，配集成测试与 ShellCheck 全绿 CI。

[源码与说明](https://github.com/h1neolzr7f/linux-headless-guardian) · [SSRF 防护模块](https://github.com/h1neolzr7f/linux-headless-guardian/blob/main/guardian/ssrf.py) · [CI](https://github.com/h1neolzr7f/linux-headless-guardian/actions/workflows/ci.yml)

### [lean-harness-audit](https://github.com/h1neolzr7f/lean-harness-audit)

本人自研闭源多 Agent Lean 4 求解 Harness 的**开源审计与防作弊门禁**：0ms 嵌套注释/字符串词法预检（拦截 `sorry`/`admit`/`native_decide`/`axiom` 与 TCB 漂移）、`/proc/meminfo` OOM 守护与进程组超时清理、`#print axioms` 校验、**12 项实战工程翻车复盘**（迭代校验 `22.3s → 11.2s`、单遍双内核 `252.5s → 62.6s`），附三语架构与遥测交互看板。

[在线架构与遥测看板](https://h1neolzr7f.github.io/lean-harness-audit/) · [源码与 CLI](https://github.com/h1neolzr7f/lean-harness-audit) · [12 项工程复盘](https://github.com/h1neolzr7f/lean-harness-audit/blob/main/docs/FAILURE_MODES.md) · [CI](https://github.com/h1neolzr7f/lean-harness-audit/actions/workflows/ci.yml)

### [geovec-math-flow](https://github.com/h1neolzr7f/geovec-math-flow)

**CPVF-v6** 水密平滑单元 + 5-Stop 渐变 + 余维-1 独立墨线矢量化与解析 Cauchy–Poisson 引擎，附 16 条 Lean 4.34.1 辅助核验与 **三语在线生产级矢量工坊**（4 位 CC BY-NC-SA 4.0 AI 娘立绘 4K 卷帘放大、一键提线稿、点选局部换色、零服务器传图矢量化与 SVG/4K PNG 导出）。

[在线三语矢量工坊](https://h1neolzr7f.github.io/geovec-math-flow/) · [源码与说明](https://github.com/h1neolzr7f/geovec-math-flow) · [16 条 Lean 4 核验](https://github.com/h1neolzr7f/geovec-math-flow/blob/main/lean/GeoVecTheorems.lean) · [双轨 CI](https://github.com/h1neolzr7f/geovec-math-flow/actions/workflows/ci.yml)

### [verified-c99-kernels](https://github.com/h1neolzr7f/verified-c99-kernels)

零依赖验证 C99 微算子库：34 条纯核心 Lean 4.36.0（零 Mathlib）等价性核验 + Lean AST → C99 字节级生成一致性校验，覆盖 SWAR popcount / bitrev / 魔数除法 / CRC32 / 快速倍增斐波那契 / Varint / 精确绕数 / 折线自交扫描线 / 64-bit 4-band SimHash，配 ASan+UBSan 与 614,536 差分用例全绿 CI。

[源码与说明](https://github.com/h1neolzr7f/verified-c99-kernels) · [34 条公理审计](https://github.com/h1neolzr7f/verified-c99-kernels/blob/main/lean/AxiomAudit.lean) · [CI](https://github.com/h1neolzr7f/verified-c99-kernels/actions/workflows/verify.yml)

### [grokbot-lite](https://github.com/h1neolzr7f/grokbot-lite)

让 Grok Bot 远程执行在无图形界面的 Linux VPS 上稳定轻量化运行（当前 **v0.4.0**）。提供零 Electron 纯 Node 抽取（仅 **6.1–7.4 MB，磁盘 -98.6%**）、1 字节 RunAsNode 补丁 + V8 双上限抗长跑调优（**~104 MB cgroup / 139 MB PSS**，原桌面版 ~740 MB）、运维三件套（`proxy`/`logs`/`doctor --auto-heal`）与 **78 项** Bats 测试。

[源码与说明](https://github.com/h1neolzr7f/grokbot-lite) · [Release v0.4.0](https://github.com/h1neolzr7f/grokbot-lite/releases/latest) · [内存基准](https://github.com/h1neolzr7f/grokbot-lite/blob/main/docs/benchmark.md)

### [Nai学长工作室](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade)

把本地图库、提示词、批量生成和后处理放在同一个工作台中（当前 **v1.5.2**）。后端使用 Python、FastAPI 和 SQLite，工作区使用 TypeScript，配跨平台 Docker 与可复现基准（标签规范化 **4.02M/s**、草稿读取 **19k/s**）。任务入队时固定参数，对扣费结果未知的任务不自动重试。

[源码与说明](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade) · [Windows 下载](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade/releases/latest) · [升级说明](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade/blob/main/docs/UPGRADE.md)

### [Manga-NAI-GPT](https://github.com/h1neolzr7f/Manga-NAI-GPT)

一个故事变成漫画（当前 **v1.6.12**）：粘贴整段故事，AI 导演自动拆页分镜、定角色外貌、出图并嵌字成整章；支持换角色、改字幕、改一块、分层、PSD 导入导出。实测 CJK 禁则换行 **271k ops/s**、3 气泡避脸排布 **0.42ms/页**，配 Docker 与 CI。

[源码与说明](https://github.com/h1neolzr7f/Manga-NAI-GPT) · [Release](https://github.com/h1neolzr7f/Manga-NAI-GPT/releases/latest) · [上手指南](https://github.com/h1neolzr7f/Manga-NAI-GPT/blob/main/docs/QUICK_START_BEGINNER.md)

### [丁真笔记本](https://github.com/h1neolzr7f/dingzhen-notebook)

将已经完成、且有权查看的试卷整理为本地错题本（当前 **v1.3.4**），包含采集、PaddleOCR、人工校对、复习和组卷（官方字段不可覆盖不变式）。实测 2,000 题校验 **37.4k/s**、答案解析 **772k/s**，提供合成回归数据与 pytest CI。

[源码与说明](https://github.com/h1neolzr7f/dingzhen-notebook) · [Windows / Android 下载](https://github.com/h1neolzr7f/dingzhen-notebook/releases/latest) · [测试工作流](https://github.com/h1neolzr7f/dingzhen-notebook/blob/main/.github/workflows/tests.yml)

> 涉及第三方平台的工具均为非官方项目，与相关平台没有隶属关系。

## 其他活跃工程与课程实践

| 项目 | 内容与最新实测状态 | 主要技术 |
| --- | --- | --- |
| [DSH Edge Orchestrator](https://github.com/h1neolzr7f/dsh-edge-orchestrator) | 跨设备 Agent 编排系统，3 节点 TLS Docker 编排、38 defs Schema 校验、10-node DAG 34.3k ops/s、TLS p50 0.65ms | Go、Dart / Flutter、Node.js、Docker |
| [边缘图阁 GalleryEdge](https://github.com/h1neolzr7f/GalleryEdge) | 作品索引 + 运维面板（v1.0.0），211 项 pytest 全绿、FTS5 检索 1,608 QPS、Docker 与架构/基准文档 | Python、TypeScript、SQLite / Turso、Cloudflare Worker |
| [DSH Optimized Config](https://github.com/h1neolzr7f/dsh-optimized-config) | **v2.0.0** 零依赖全栈便携整包（221 MiB：Node v24 + DSH + 6 插件 + 离线 MCP + 权限/预算护栏 + 5 项 Bats 沙盒测试） | Bash、Node 24、MCP、Bats |
| [DSH Go Custom](https://github.com/h1neolzr7f/dsh-go-custom) | DSH Go 开源定制打包工具链（`v1.6.1-jiaren.3` APK、5 校验位重打包、跨版本无损迁移、6 项单测与基准） | Python、Bash、Android APK |
| [yizi](https://github.com/h1neolzr7f/yizi) | 漫画对白识别与中文回填（v1.0.0），68 项 pytest 全绿、Docker 与 832×1216 整页管线基准（314 ms/页） | Python、OCR、OpenCV、Docker |
| [理塘百宝箱](https://github.com/h1neolzr7f/litang-baibaoxiang) | **v2.4.4** 本地超分、自动打码与跨平台无头 PNG 元数据清理 CLI（513.5 MiB/s），43 项自动化测试 | Python、OpenCV、Pytest |
| [傅丽蝇梦](https://github.com/h1neolzr7f/fuli-yingmeng-wip) | MaleCNS-600b 果蝇连接组弹幕仿真（2,343 FPS）、独立 Pillow POV 渲染器、`FOCUS` 评估与性能门控 CMA | JavaScript、Python、Docker |
| [樱夜·尸潮](https://github.com/h1neolzr7f/sakurayo-zombietide) | **v4.4.6** 离线 Roguelite 射击，5 道离线 QA 门禁（168 WebP / 6 扩展包 / 零 Playwright Node VM 单测） | Canvas、JavaScript、Android WebView |
| [箱庭的镇魂曲 MV](https://github.com/h1neolzr7f/hakoniwa-requiem-mv) | 叙事绘本风 AI MV 制作工程，内置 49 镜头 / 42 行逐字歌词一致性校验 CLI 与单测 | TypeScript、Remotion、Python |
| [国考真题汇编与题库](https://github.com/h1neolzr7f/guokao-real-exams-2022-2026) | 2022–2026 国考 15 卷行测（1,974 题）+ 15 套申论汇编及[分类题库](https://github.com/h1neolzr7f/guokao-exam-bank)（含离线单页 Web 刷题器/错题本导出与 CLI） | Python、HTML/JS、Markdown |
| [智能鱼缸](./projects/smart-aquarium) | STM32 水质监测、自动投喂/换水与 MQTT 上报，附无硬件主机端数字孪生仿真 `sim/aquarium_sim.py` 与单测 | C、STM32、ESP8266、Python |
| [工地安全识别](https://github.com/h1neolzr7f/smart-site-safety) | 解耦 `safety_engine/` 姿态规则引擎（13.2k poses/s）、SQLite WAL 告警库与巡检报告 CLI、Docker 与 pytest | Python、YOLO、OpenCV、Streamlit |
| [体育馆预约](https://github.com/h1neolzr7f/campus-sport) | 场地预约与器材借还，全栈 MySQL 8 Docker Compose、文件上传安全加固（10 单测）、V1–V4 迁移与 278 接口清单 | Spring Boot、MySQL、Vue 3、Docker |
| [学生管理](https://github.com/h1neolzr7f/student-manager) | 独立 Swing JTable + 实时搜索 + CSV 导入导出、`--local` 零库持久化、`--cli` 与 18 项纯 Java 单测 | Java、Swing、JDBC、Docker |

更多实现阅读入口见 [项目经历](./项目经历.md)。

## 仓库与归档说明

本仓库保存智能鱼缸代码，其余项目在独立仓库维护。活跃主线分别为 `Manga-NAI-GPT`、`NaiXueZhang-Studio-Upgrade`、`sakurayo-zombietide`；第三方开源社区接力维护仓为 `apk-reverse`（上游 `codeberg.org/reverse-skill-lab/apk-reverse`，不列作个人原创作品）。旧历史线与交接仓（`Manga-Editor-Desu-NAI`、`NaiXueZhang-Studio`、`NaiXueZhang-Studio-Dev`、`pixiv-nai-gallery-public`、`NaiXueZhang-Phone-APK`、`sakurayo-v46-handoff`）及纯上游收藏 Fork 均已规范标为 `Archived`。

公开署名使用 GitHub 账号，不收录真实身份信息、设备密钥、私人运行数据与完整训练集。演示账号仅用于本地运行。

## AI 形式化验证 Harness 压测产出（Lean 4 + Mathlib · 43 仓）

> **立场与边界说明**：本人是软件/系统工程师，并非传统数学研究者。以下 43 个零 `sorry` Lean 4 仓库均由自研闭源多 Agent 求解 Harness 驱动大模型协作生成，用于对形式化验证流水线与反作弊审计做高强度压测；仅主张通过 Lean 4 + Rust `nanoda_bin` 双内核与公网 GitHub Actions 机械核验，未经数学期刊同行评审。开源审计工具与 12 项工程复盘见 **[lean-harness-audit](https://github.com/h1neolzr7f/lean-harness-audit)**。

- **[43 仓验证总索引（litang-academic-club）](https://github.com/h1neolzr7f/litang-academic-club)**（[在线索引](https://h1neolzr7f.github.io/litang-academic-club/) · [Zenodo 合集 (43)](https://zenodo.org/communities/litang-academic-club/) · [llms.txt](https://h1neolzr7f.github.io/litang-academic-club/llms.txt)）：6 仓双内核验证集（32,266L Lean 4.34.1，含 `sharp-ball-l1-cotype-lean`、`quantum-mass-gap-locality-lean`、`haldane-aklt-spectral-gap-lean`、`hilbert-l1-lipschitz-extension-lean`、`lang-plaut-doubling-hilbert-lean`、`l1-markov-cotype-two-lean`）+ 37 仓第三方 `open-math-agents` 基准批量验证集（37,605L Lean 4.33.1）。
