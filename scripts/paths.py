"""学习系统路径解析与最小骨架初始化（供 agent 与测试复用）。

优先级与 SKILL.md 一致：
1. 项目 AGENTS.md 中明确指定且存在可写的共享学习系统目录；
2. 环境变量 TEACH_WHILE_DOING_DIR（兼容旧名 LEARNING_SYSTEM_DIR）；
3. 当前工作区相对目录 ./学习系统/。
"""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

_PATH_KEYS = ("TEACH_WHILE_DOING_DIR", "LEARNING_SYSTEM_DIR")
_SHARED_DIR_RE = re.compile(
    r"[`'\"]?((?:[A-Za-z]:[/\\]|/)[^\s`'\"]*?(?:学习系统|learning-system))"
)


def _iter_agents_md(start: Path):
    cur = start.resolve()
    for d in (cur, *cur.parents):
        p = d / "AGENTS.md"
        if p.is_file():
            yield p


def _shared_dir_from_agents_md(start: Path) -> Path | None:
    for p in _iter_agents_md(start):
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for m in _SHARED_DIR_RE.finditer(text):
            cand = Path(m.group(1))
            if cand.is_dir() and os.access(cand, os.W_OK):
                return cand.resolve()
    return None


def resolve_learning_system_dir(workspace: str | os.PathLike[str] | None = None) -> Path:
    ws = Path(workspace).expanduser().resolve() if workspace else Path.cwd().resolve()
    shared = _shared_dir_from_agents_md(ws)
    if shared is not None:
        return shared
    for key in _PATH_KEYS:
        raw = os.environ.get(key)
        if raw:
            cand = Path(raw).expanduser()
            if not cand.is_absolute():
                cand = ws / cand
            return cand.resolve()
    return (ws / "学习系统").resolve()


def ensure_learning_system(root: str | os.PathLike[str], create: bool = True) -> Path:
    root_p = Path(root).expanduser().resolve()
    if not create:
        return root_p
    (root_p / "events").mkdir(parents=True, exist_ok=True)
    skeletons = {
        "skills.yaml": "skills: []\n",
        "profile.md": "# 学习者画像（Learner Profile）\n\n> 由 events/ 汇总生成；任务开始读本文件定档，任务结束按复现结果更新。\n",
        "glossary.md": "# 共享词汇库（Glossary）\n\n",
    }
    for name, content in skeletons.items():
        fp = root_p / name
        if fp.exists():
            continue
        try:
            with open(fp, "x", encoding="utf-8", newline="\n") as f:
                f.write(content)
        except FileExistsError:
            pass
    return root_p


def main() -> None:
    ap = argparse.ArgumentParser(description="解析/初始化学习系统目录")
    ap.add_argument("--workspace", default=None, help="工作区目录（默认当前目录）")
    ap.add_argument(
        "--ensure",
        action="store_true",
        help="创建 events/ 与最小骨架文件（不覆盖已有文件）",
    )
    args = ap.parse_args()
    root = resolve_learning_system_dir(args.workspace)
    if args.ensure:
        ensure_learning_system(root)
    print(root)


if __name__ == "__main__":
    main()
