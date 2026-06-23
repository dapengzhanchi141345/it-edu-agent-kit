# IT Edu Agent Kit 🎓

**信息科技教学智能体工具包** — 面向初中信息科技教师的 AI Agent 技能集合

---

## 概述

本仓库收录了 1 个 Agent + 6 个核心 Skill，覆盖初中信息科技教学的**全链条**：课程设计 → 编程教学 → 出题测评 → 环境配置 → 视觉设计 → 跨学科融合。

基于 [WorkBuddy](https://www.codebuddy.cn) AI 助手平台，每个 Skill 是独立的 Markdown 指令文件，加载即可赋予 AI 对应的教学专业能力。

---

## 目录结构

```
it-edu-agent-kit/
├── agents/
│   └── it-edu-unified-backup.md      # 信息技术教学全能替补 V4
├── skills/
│   ├── it-edu-cross-training/         # 全员交叉训练 — 6角色 SOP
│   ├── teaching-system-arch/          # 教学系统架构配置师
│   ├── pyodide-teach-best-practices/  # Pyodide 在线 Python 教学最佳实践
│   ├── edu-color-master/              # 教育系统配色设计大师
│   ├── visualizer-color-master/       # 视觉设计 Token 系统
│   └── physics-exam-grader/           # 物理试卷智能评阅体
├── .gitignore
└── README.md
```

---

## 内容说明

### Agent

| 名称 | 版本 | 说明 |
|------|------|------|
| **it-edu-unified-backup** | V4.0 | 教学团全能替补，可接替程导思/柯智码/申考衡/配境师/陈设计/融贯通 6 大角色 |

### Skills

| 技能 | 定位 | 核心能力 |
|------|------|---------|
| **it-edu-cross-training** | ⭐ 核心技能 | 6大角色完整 SOP：课标解读、Python 编程教学、AI 出题、Ansible 部署、互动课件设计、STEM 跨学科融合 |
| **teaching-system-arch** | ⭐ 核心技能 | 课型分析 → 工具裁剪 → 组件选型 → 生成单 HTML 教学系统。不套模板，因课制宜 |
| **pyodide-teach-best-practices** | 🛠 技术技能 | Pyodide v0.25+CodeMirror 5 在线编程系统：stdout 捕获、input mock、第三方库处理、无限循环防护、错误友好翻译 |
| **edu-color-master** | 🎨 设计技能 | 6 层色彩架构设计（品牌色+语义色+渐变+深色模式），紫色渐变专精，WCAG 无障碍保障 |
| **visualizer-color-master** | 🎨 设计技能 | 完整 Design Token 系统（Blue-Gold），侧边栏暗色主题方案，竞赛级配色检查清单 |
| **physics-exam-grader** | 📐 教学技能 | 全学段物理评阅（中考→高考→大学→竞赛），五维融通分析：理论×实验×历史×习题×进阶 |

---

## 使用方式

### 在 WorkBuddy 中使用

1. 下载 `.workbuddy/skills/` 下的技能目录到本地 `~/.workbuddy/skills/`
2. 加载技能：`Skill({ skill: "it-edu-cross-training" })`
3. 开始对话即可获得对应角色的专业能力

### 独立阅读

每个 `SKILL.md` 是自包含的指令文档，可用任何 Markdown 阅读器打开查看。

---

## 适用场景

| 场景 | 推荐技能组合 |
|------|-------------|
| 设计一堂新课 | `it-edu-cross-training` + `teaching-system-arch` |
| 搭建 Python 在线练习系统 | `pyodide-teach-best-practices` + `edu-color-master` + `visualizer-color-master` |
| 批量部署机房环境 | `it-edu-cross-training` → 配境师模式 |
| 批改物理试卷 | `physics-exam-grader` |
| 制作竞赛级教学系统 UI | `edu-color-master` + `visualizer-color-master` |

---

## 许可

MIT License — 自由使用、修改、分享。

---

## 作者

**李彦明**（李老师） — 初中信息科技教师 · MT5 量化开发者
