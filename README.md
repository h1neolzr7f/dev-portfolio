# 项目索引

这里整理我公开维护的形式化数学研究、本地优先 AI 与系统工程工具，以及课程实践。每个项目的代码、运行说明与验证边界以对应仓库为准。

## 形式化数学与数学物理（Lean 4 + Mathlib · 43 篇 · 43 枚 Zenodo DOI）

- **[理塘学术俱乐部（Litang Academic Club）](https://github.com/h1neolzr7f/litang-academic-club)**（[在线 SSR 索引页](https://h1neolzr7f.github.io/litang-academic-club/) · [Zenodo 官方合集 (43)](https://zenodo.org/communities/litang-academic-club/) · [llms.txt](https://h1neolzr7f.github.io/litang-academic-club/llms.txt)）：共收录 **43 篇**零 `sorry`、零 `native_decide`、仅用标准公理的 Lean 4 + Mathlib 机器验证成果（合计 **69,871 行** Lean 4、**438 页**预印本 PDF）：
  - **Tier 0 · 双内核 + 独立公网 CI 认证旗舰（6 / 6 仓 · Lean 4.34.1 + 独立 Rust `nanoda_bin` · 32,266L · 31 条纯 Mathlib 主定理）**：
    - [sharp-ball-l1-cotype-lean](https://github.com/h1neolzr7f/sharp-ball-l1-cotype-lean)（`v1.1.0` 9/9 纯 Mathlib：$\varphi_2$ 零正则性精确最优与唯一性 $K=8$、Ball 扩张显式改进上界 $2\sqrt{2},\,8\sqrt{2}/\pi$ 与 6× 锚点回收连续 $L_1$ Markov cotype 2 $C^2\le 32/52$）
    - [quantum-mass-gap-locality-lean](https://github.com/h1neolzr7f/quantum-mass-gap-locality-lean)（5/5 无条件：任意图 Lieb–Robinson、无围道实高斯 Hastings 指数聚类、LSM / Affleck–Lieb、周期 AKLT 唯一性与指数聚类）
    - [haldane-aklt-spectral-gap-lean](https://github.com/h1neolzr7f/haldane-aklt-spectral-gap-lean)（无条件周期 AKLT 谱间隙 $\gamma_L \ge 1/6$、Knabe $m=3$、有限维 Trotter 空间转移正定性与 11.9× 锐化 Haldane 自举）
    - [hilbert-l1-lipschitz-extension-lean](https://github.com/h1neolzr7f/hilbert-l1-lipschitz-extension-lean)（Ball 1992 Hilbert→$\ell_1/L_1$ 显式扩张常数 $9\sqrt{2}, 18$ 与连续 $L_1(\Omega,\mu)$ 非可逆 Markov cotype 2）
    - [lang-plaut-doubling-hilbert-lean](https://github.com/h1neolzr7f/lang-plaut-doubling-hilbert-lean)（100% 无微分 Lang–Plaut 2001 反例：30.9× 锐化倍增常数 2,484 与无穷维实 Hilbert 空间紧致反例）
    - [l1-markov-cotype-two-lean](https://github.com/h1neolzr7f/l1-markov-cotype-two-lean)（35.7% 锐化 $\ell_1$ 度量 Markov cotype 2，$C^2 = 1944/3888$，任意指标集与非可逆平稳链）
  - **Tier 1–3 · OMA 第三方基准公网 CI（37 / 37 仓 · Lean 4.33.1 · 37,605L）**：全部实机跑通 GitHub Actions 内核编译、`#print axioms` 审计与 `DEVIATIONS.md` 声明核验。

## 原创算法、形式化系统与本地优先 AI 主力

### [geovec-math-flow](https://github.com/h1neolzr7f/geovec-math-flow)

**Cauchy–Poisson Varifold Flow (CPVF)** 原生矢量空间建模与生成引擎：以闭式双层/单层势能、端点涡旋消除、SRVF 弹性商空间、零自交曲线缩短流与离散 Helmholtz–Hodge 分层取代栅格像素与网格划分（率失真衰减 $\alpha\approx 1.27 >$ 小波 $0.68$），附 **16 条 Lean 4.34.1 + Mathlib 形式化定理**、**60fps 无限缩放 WebGL2 交互实验室** 与 PyTorch 双轨全绿 CI。

[在线 WebGL2 交互实验室](https://h1neolzr7f.github.io/geovec-math-flow/) · [源码与说明](https://github.com/h1neolzr7f/geovec-math-flow) · [16 条 Lean 4 定理](https://github.com/h1neolzr7f/geovec-math-flow/blob/main/lean/GeoVecTheorems.lean) · [双轨 CI](https://github.com/h1neolzr7f/geovec-math-flow/actions/workflows/ci.yml)

### [verified-c99-kernels](https://github.com/h1neolzr7f/verified-c99-kernels)

零依赖形式化验证 C99 微算子库：**34 条纯核心 Lean 4.36.0（零 Mathlib）全称等价定理** + **Lean AST → C99 字节级生成一致性校验**，覆盖 SWAR popcount（**23.7×**）/ bitrev / 魔数除法（**4.8×**）/ CRC32 Slicing-by-4（**7.6×**）/ 快速倍增斐波那契（**289×**）/ Varint（**2.7×**）/ 精确绕数（**8.1×**）/ 折线自交扫描线 / 64-bit 4-band SimHash 零漏检，配 **ASan+UBSan** 与 **614,536** 差分用例全绿 CI。

[源码与说明](https://github.com/h1neolzr7f/verified-c99-kernels) · [34 条公理审计](https://github.com/h1neolzr7f/verified-c99-kernels/blob/main/lean/AxiomAudit.lean) · [CI](https://github.com/h1neolzr7f/verified-c99-kernels/actions/workflows/verify.yml)

### [linux-headless-guardian](https://github.com/h1neolzr7f/linux-headless-guardian)

从 24/7 无头 Linux 实战主机提炼的零第三方依赖高可用自愈套件：包含**双端口零信任反向隧道守门桥**（HTTP 路由/大小硬白名单 + 严防回环/内网/云元数据/十六进制与八进制混淆 IP SSRF + 强制 `Connection: close` 防走私）、**纯 stdlib `asyncio` 亚秒级代理自愈反应器**（仅外科摘除死节点连接 + 原子遥测 JSON）、**IFB 对称 CAKE SQM + DSCP EF QoS**、zstd zram 内存压缩、OOM 免疫与加固 systemd 单元，配完整集成测试 + ShellCheck 全绿 CI。

[源码与说明](https://github.com/h1neolzr7f/linux-headless-guardian) · [SSRF 防护模块](https://github.com/h1neolzr7f/linux-headless-guardian/blob/main/guardian/ssrf.py) · [CI](https://github.com/h1neolzr7f/linux-headless-guardian/actions/workflows/ci.yml)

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
