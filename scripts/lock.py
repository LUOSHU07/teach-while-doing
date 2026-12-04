"""跨进程原子文件锁（多 agent 并发写共享单文件用）。

用法：
    from scripts.lock import FileLock
    with FileLock("profile.md.lock", timeout=5.0):
        # 读-改-写 profile.md（锁内串行，安全）
"""
from __future__ import annotations

import os
import time


class FileLock:
    def __init__(self, lock_path: str, timeout: float = 5.0, poll: float = 0.02):
        self.lock_path = lock_path
        self.timeout = timeout
        self.poll = poll

    def acquire(self) -> bool:
        deadline = time.time() + self.timeout
        while True:
            try:
                # O_CREAT | O_EXCL 原子创建：只有第一个进程能成功
                fd = os.open(self.lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, str(os.getpid()).encode())
                os.close(fd)
                return True
            except FileExistsError:
                if time.time() >= deadline:
                    return False
                time.sleep(self.poll)

    def release(self) -> None:
        try:
            os.remove(self.lock_path)
        except FileNotFoundError:
            pass

    def __enter__(self):
        if not self.acquire():
            raise TimeoutError(f"获取锁超时: {self.lock_path}")
        return self

    def __exit__(self, *exc):
        self.release()
        return False
