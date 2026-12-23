# 完成即教学（Teach While Doing）

一个跨 Agent 的教学协议与共享学习者画像系统：Agent 在帮用户完成任务的同时教会用户怎么做，并把可验证的学习证据写入共享画像，让本机所有 Agent 都知道用户的掌握度，避免每个 Agent 都从零了解用户。

![系统架构](assets/architecture.png)

## 核心理念

- **完成即教学**：不是任务结束后才「讲一遍」，而是在执行过程中边做边教。
- **证据驱动**：掌握度由复现证据决定，不靠主观打分。
- **跨 Agent 共享**：多个 Agent 读写同一份学习者画像。

## 四步教学闭环

```
诊断 → 最小帮助 → 独立复现 → 延迟抽查
```

- **诊断**：先让用户展示已有尝试或思路，或问一个能暴露理解程度的问题。
- **最小帮助**：只给到能让用户前进的最小提示，不直接给答案。
- **独立复现**：让用户在没有帮助的情况下重做一遍，验证是否真会。
- **延迟抽查**：隔一段时间再问，检验是否真正保持与迁移。

## 掌握度状态机

`未验证 → 理解 → 提示下完成 → 独立完成 → 保持·迁移通过`

只依据复现证据升档：能独立重做且说得出「为什么」才算掌握，只会打命令不算。

## 共享学习者画像

默认位置：当前工作区相对目录 `./学习系统/`，零配置即可用。若项目 `AGENTS.md` 明确指定共享目录（或设置环境变量 `TEACH_WHILE_DOING_DIR`）且目录可写，则使用该外部共享目录，让本机多个 Agent 共用同一份画像；不会因询问路径阻塞任务。

| 文件 | 作用 |
|---|---|
| `skills.yaml` | 稳定技能 ID + 别名 |
| `events/` | 追加式事件日志（只增不改） |
| `profile.md` | 画像（会话结束更新，须引用复现证据） |
| `glossary.md` | 自扩增词汇库（查重后追加） |

技能包本体版本由维护者单独维护；运行中的 Agent 不写 `skill-version.md`、不修改技能包文件。

## 并发安全

多 Agent 并发写共享文件时：

- `events/` 每个事件一个独立文件，天然无冲突。
- `profile.md` / `glossary.md` 写前**必须加文件锁**（见 `scripts/lock.py`），否则会丢更新——压力测试实测并发读-改-写丢 87.5%、并发追加丢 25%，加锁后归零。
- 技能包本体（`SKILL.md`、`assets/`、`references/`）运行期只读，改进由维护者通过独立变更流程统一提交与分发。

## 目录结构

```
teach-while-doing/
├── LICENSE                # 木兰宽松许可证，第2版（Mulan PSL v2）
├── SKILL.md               # skill 定义（触发条件、四步闭环、并发约定）
├── assets/
│   ├── architecture.png   # 系统架构图
│   ├── obsidian-note.md   # 学习笔记模板
│   └── event.md           # 事件日志模板
├── references/
│   ├── pedagogy.md        # 教学法证据基础
│   └── domains.md         # 辅助知识扩充 · 学科指南
└── scripts/
    └── lock.py            # 跨进程原子文件锁
```

## 快速开始

1. 将 `SKILL.md` 连同 `assets/`、`references/`、`scripts/` 装入各 Agent 的 skill 目录。
2. 默认无需配置：学习记录会写入当前工作区的 `./学习系统/`；如需跨 Agent 共享，在项目 AGENTS.md 指定共享目录或设置 `TEACH_WHILE_DOING_DIR`。
3. 每个 Agent 写 `profile.md` / `glossary.md` 前，用 `scripts/lock.py` 加锁。

## 教学法依据

见 `references/pedagogy.md`：认知负荷理论、认知学徒制、生成性学习（Kapur 2008）、支架（Wood 1976）、刻意练习等。

## 许可

本项目采用木兰宽松许可证，第2版（Mulan PSL v2），详见 `LICENSE`。
