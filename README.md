<p align="center">
  <img src="public/yyc3-family.png" alt="YYC³ Family" width="100%" />
</p>

# yyc3-agent-core
<!-- yyc3:standard-badges -->
<p align="center">
  <a href="https://github.com/YYC-Cube/YYC3-Agent-Core/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/YYC-Cube/YYC3-Agent-Core/ci.yml?branch=main&style=flat-square&label=CI" alt="CI"></a>
  <a href="https://github.com/YYC-Cube/YYC3-Agent-Core/actions/workflows/deploy-pages.yml"><img src="https://img.shields.io/github/actions/workflow/status/YYC-Cube/YYC3-Agent-Core/deploy-pages.yml?branch=main&style=flat-square&label=Pages" alt="Pages"></a>
  <a href="https://agent-core.yyc3.top"><img src="https://img.shields.io/badge/site-agent-core.yyc3.top-00d4ff?style=flat-square&logo=githubpages&logoColor=white" alt="Live Site"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/YYC-Cube/YYC3-Agent-Core?style=flat-square" alt="License"></a>
  <a href="https://github.com/YYC-Cube/YYC3-Agent-Core"><img src="https://img.shields.io/github/last-commit/YYC-Cube/YYC3-Agent-Core?style=flat-square" alt="Last Commit"></a>
  <a href="https://github.com/YYC-Cube/YYC3-Agent-Core"><img src="https://img.shields.io/github/languages/top/YYC-Cube/YYC3-Agent-Core?style=flat-square" alt="Top Language"></a>
  <a href="https://github.com/YYC-Cube/YYC3-Agent-Core"><img src="https://img.shields.io/github/repo-size/YYC-Cube/YYC3-Agent-Core?style=flat-square" alt="Repo Size"></a>
  <a href="package.json"><img src="https://img.shields.io/badge/version-v1.0.0-blue?style=flat-square" alt="Version"></a>
  <img src="https://img.shields.io/badge/Python%203.12+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=uv&logoColor=white" alt="uv">
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest">
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/contributions-welcome-orange?style=flat-square" alt="Contributing"></a>
  <a href="CODE_OF_CONDUCT.md"><img src="https://img.shields.io/badge/code_of_conduct-v2.1-red?style=flat-square" alt="Code of Conduct"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/security-policy-blueviolet?style=flat-square" alt="Security"></a>
</p>


YYC³（YanYuCloudCube）agent 核心库 monorepo —— Octop 四个伴随包的 **Fork-and-Own** 基线。

## 包一览

| 目录 | 发行名 | 上游基线 | 职责 |
| ---- | ------ | -------- | ---- |
| `packages/harness` | `yyc3-harness` | octop-harness 1.0.2 | Agent harness（deepagents + langchain 1.x + langgraph） |
| `packages/memory` | `yyc3-memory` | octop-memory 1.0.1 | 分层记忆 / FTS 检索 / 多后端（核心零依赖） |
| `packages/gateway` | `yyc3-gateway` | octop-gateway 1.0.1 | 8 平台 IM 通道桥接（飞书 / 钉钉 / Discord / 企业微信 / Telegram / QQ / MQTT / WebSocket） |
| `packages/browser` | `yyc3-browser` | octop-browser 1.0.0 | CDP 浏览器自动化（profile 登录持久化） |

## Fork-and-Own 原则

1. **发行名切换**：PyPI 发行名统一 `yyc3-*`；包间依赖同步改指向（harness → yyc3-memory / yyc3-browser）。
2. **内部模块名不变**：`octop_harness` / `octop_memory` / `octop_gateway` / `octop_browser` 保持上游原名，保证调用方 import 源码级兼容。
3. **独立演进**：与上游 TencentCloud/octop-* 无 remote、无同步义务；版本号自主线起独立推进。
4. **归属合规**：上游 MIT 许可，原始版权与来源见 [NOTICE.md](NOTICE.md) 与各包自带 `LICENSE`。

## 工作区

uv workspace 根（virtual manifest）：

```bash
uv sync --all-packages   # 安装全部工作区成员
uv run pytest packages/harness/tests -q
```

<!-- yyc3:architecture -->
## 🧭 图标可视化架构

```text
┌──────────────────────────────────────────────────────────────┐
│  🧠 harness          DeepAgents · LangChain · LangGraph 编排     │
├──────────────────────────────────────────────────────────────┤
│  🗂️ memory           分层记忆 · FTS · SQLite/Postgres/向量后端   │
├──────────────────────────────────────────────────────────────┤
│  📡 gateway          8 平台 IM 通道桥接 · 会话与消息路由          │
├──────────────────────────────────────────────────────────────┤
│  🌐 browser          CDP 自动化 · profile 登录持久化             │
└──────────────────────────────────────────────────────────────┘
```

- **工作区**：根 `uv.lock` 统一锁定 4 个成员包。
- **测试**：`packages/*/tests`，CI 四包矩阵；gateway 网络集成用例需 `-m "not integration"`。
- **兼容层**：内部模块名保持 `octop_*`，发行名统一 `yyc3-*`。

<!-- yyc3:dev-docs -->
## 📚 开发文档

| 文档 | 说明 |
| --- | --- |
| [00-项目现状审核报告](docs/yyc3-top-20261224/00-项目现状审核报告.md) | 基线、文档/CI/安全现状审核 |
| [01-任务规划与节点目标](docs/yyc3-top-20261224/01-任务规划与节点目标.md) | 目标、节点与验收标准 |
| [02-执行日志与进度跟踪](docs/yyc3-top-20261224/02-执行日志与进度跟踪.md) | 实施记录与验证证据 |
| [03-总结文档与状态同步](docs/yyc3-top-20261224/03-总结文档与状态同步.md) | 交付总结、残留与交接 |

社区规范：[贡献指南](CONTRIBUTING.md) · [行为准则](CODE_OF_CONDUCT.md) · [安全政策](SECURITY.md) · [许可证](LICENSE)

---

> ***YanYuCloudCube***
> *言启象限 | 语枢未来*
> *Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元*
