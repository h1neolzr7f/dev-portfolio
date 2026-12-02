# 项目索引

这里整理我公开维护的工具，以及其他工程和课程实践。每个项目的代码、运行说明和限制以对应仓库为准。

## 本地工具

### [Nai学长工作室](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade)

把本地图库、提示词、批量生成和后处理放在同一个工作台中。后端使用 Python、FastAPI 和 SQLite，工作区使用 TypeScript。

项目中值得查看的部分是图库检索、任务状态持久化和付费生成的失败处理。任务入队时固定参数，对扣费结果未知的任务不自动重试；具体规则见项目 README。

[源码与说明](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade) · [Windows 下载](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade/releases) · [升级说明](https://github.com/h1neolzr7f/NaiXueZhang-Studio-Upgrade/blob/main/docs/UPGRADE.md)

### [丁真笔记本](https://github.com/h1neolzr7f/dingzhen-notebook)

将已经完成、且有权查看的试卷整理为本地错题本，包含采集、OCR、校对、复习和组卷。桌面端使用 Python，提供 Android 采集端。

题目缺少官方答案、解析或必要证据时进入待校对，AI 不覆盖官方字段。仓库提供合成回归数据和 pytest 测试。Android APK 目前使用 debug 证书，适合个人侧载。

[源码与说明](https://github.com/h1neolzr7f/dingzhen-notebook) · [Windows / Android 下载](https://github.com/h1neolzr7f/dingzhen-notebook/releases) · [测试工作流](https://github.com/h1neolzr7f/dingzhen-notebook/blob/main/.github/workflows/tests.yml)

### [Manga-NAI-GPT](https://github.com/h1neolzr7f/Manga-NAI-GPT)

一个故事变成漫画（当前 v1.6.12）：粘贴整段故事，AI 导演自动拆页分镜、定角色外貌、出图并嵌字成整章；之后可以换角色、改字幕、改一块、分层、PSD 导入导出。本机 AI（CPU）配合自备 GPT-image / NovelAI。基于 Manga Editor Desu 的个人 fork，独立维护。

[源码与说明](https://github.com/h1neolzr7f/Manga-NAI-GPT) · [Release](https://github.com/h1neolzr7f/Manga-NAI-GPT/releases/latest) · [上手指南](https://github.com/h1neolzr7f/Manga-NAI-GPT/blob/main/docs/QUICK_START_BEGINNER.md)

历史 / NovelAI 线：[Manga-Editor-Desu-NAI](https://github.com/h1neolzr7f/Manga-Editor-Desu-NAI)（上游 [manga-editor-desu](https://github.com/new-sankaku/manga-editor-desu) 的 GPL-3.0 改版与旧 Windows 发行）。

这些工具均为非官方项目，与所涉及的第三方平台没有隶属关系。使用范围和第三方内容权利请参阅各项目说明。

## 其他工程与课程实践

| 项目 | 内容 | 主要技术 |
| --- | --- | --- |
| [智能鱼缸](./projects/smart-aquarium) | STM32 水质监测、自动投喂/换水与 MQTT 上报，附无硬件主机端数字孪生仿真与单测 | C、STM32、ESP8266、Python |
| [工地安全识别](https://github.com/h1neolzr7f/smart-site-safety) | 解耦 `safety_engine/` 姿态规则引擎（13.2k poses/s）、SQLite 告警库与巡检报告 CLI、Docker 与 pytest | Python、YOLO、OpenCV、Streamlit |
| [体育馆预约](https://github.com/h1neolzr7f/campus-sport) | 场地预约与器材借还，全栈 MySQL 8 Docker Compose、文件上传/下载安全加固、V1–V4 迁移与 278 接口清单 | Spring Boot、MySQL、Vue 3、Docker |
| [学生管理](https://github.com/h1neolzr7f/student-manager) | 独立 Swing JTable + 实时搜索 + CSV 导入导出、`--local` 零库持久化、`--cli` 与 18 项纯 Java 单测 | Java、Swing、JDBC、Docker |
| [DSH Go Custom](https://github.com/h1neolzr7f/dsh-go-custom) | DSH Go 开源定制打包工具链（5 校验位重打包、跨版本无损迁移、单测与基准） | Python、Bash、Android APK |
| [DSH Optimized Config](https://github.com/h1neolzr7f/dsh-optimized-config) | DeepSeek Harness 开箱即用配置与插件包（沙盒 Bats 集成测试 + ShellCheck 零警告） | Bash、YAML、Bats |
| [樱夜·尸潮](https://github.com/h1neolzr7f/sakurayo-zombietide) | 离线 Roguelite 射击，5 道离线 QA 门禁（168 WebP / 6 扩展包 / 零 Playwright Node VM 单测） | Canvas、JavaScript、Android WebView |
| [边缘图阁 GalleryEdge](https://github.com/h1neolzr7f/GalleryEdge) | 作品索引 + 运维面板，211 项 pytest 全绿、FTS5 检索 1,608 QPS、Docker 与架构/基准文档 | Python、TypeScript、SQLite / Turso、Cloudflare Worker |
| [DSH Edge Orchestrator](https://github.com/h1neolzr7f/dsh-edge-orchestrator) | 跨设备 Agent 编排系统，3 节点 TLS Docker 编排、协议 Schema 校验、10-node DAG 34.3k ops/s | Go、Dart / Flutter、Node.js、Docker |
| [grokbot-lite](https://github.com/h1neolzr7f/grokbot-lite) | 无头 Linux 运行 Grok Bot（约 190 MB），69 项 Bats 测试（含 16 MiB 单字节还原压测）与基准 | Bash、systemd、Electron fuses |
| [apk-reverse](https://github.com/h1neolzr7f/apk-reverse) | Android APK 逆向工程脚本集，统一 18 脚本 CLI 契约、4 大门禁与 809 项自动化测试（0 xfail） | Python、Frida、ADB |
| [yizi](https://github.com/h1neolzr7f/yizi) | 漫画对白识别与中文回填，68 项 pytest 全绿、Docker 与 832×1216 整页管线基准（314 ms/页） | Python、OCR、OpenCV、Docker |
| [理塘百宝箱](https://github.com/h1neolzr7f/litang-baibaoxiang) | 本地超分、自动打码与跨平台无头 PNG 元数据清理 CLI（513.5 MiB/s），43 项自动化测试 | Python、OpenCV、Pytest |
| [箱庭的镇魂曲 MV](https://github.com/h1neolzr7f/hakoniwa-requiem-mv) | 叙事绘本风 AI MV 制作工程，内置 49 镜头/42 行逐字歌词一致性校验 CLI 与单测 | TypeScript、Remotion、Python |
| [傅丽蝇梦（进行中）](https://github.com/h1neolzr7f/fuli-yingmeng-wip) | 果蝇连接组（MaleCNS-600b）弹幕仿真（2,343 FPS）、内置 POV 渲染器、`FOCUS` 评估与性能门控 CMA | JavaScript、Python、Docker |
| [国考真题汇编与题库](https://github.com/h1neolzr7f/guokao-real-exams-2022-2026) | 2022–2026 国考 15 卷行测（1,974 题）+ 15 套申论汇编及[分册题库](https://github.com/h1neolzr7f/guokao-exam-bank)（含离线单页 Web 刷题器/错题本导出与 CLI） | Python、HTML/JS、Markdown |

更多项目说明见[项目经历](./项目经历.md)。

## 仓库与运行数据

本仓库保存智能鱼缸代码，其余项目在独立仓库维护。漫画修图当前主线为 `Manga-NAI-GPT`，NovelAI 历史线为 `Manga-Editor-Desu-NAI`。Nai学长工作室的当前维护线为 `NaiXueZhang-Studio-Upgrade`，v1.4 保留在 `NaiXueZhang-Studio`；樱夜·尸潮的玩家入口为 `sakurayo-zombietide`，开发仓为 `sakurayo-v46-handoff`。

公开署名使用 GitHub 账号。仓库不收录真实身份信息、设备密钥、私人运行数据和完整训练数据集。演示账号只用于本地运行，部署前请修改配置，不要提交真实口令。
