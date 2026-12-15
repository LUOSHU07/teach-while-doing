"""文件锁。Windows 进程退出后自动释放并删除锁文件。"""
import os
import time


class FileLock:
    def __init__(self, lock_path: str, timeout: float = 5.0, poll: float = .02) -> None:
        self.lock_path = lock_path
        self.timeout = timeout
        self.poll = poll
        self.fd = None

    def acquire(self) -> bool:
        if self.fd is not None:
            raise RuntimeError("同一锁实例不可重入")
        deadline = time.monotonic() + self.timeout
        while True:
            try:
                if os.name == 'nt':
                    fd = os.open(self.lock_path, os.O_CREAT | os.O_EXCL | os.O_RDWR | os.O_TEMPORARY)
                else:
                    import fcntl
                    fd = os.open(self.lock_path, os.O_CREAT | os.O_RDWR, 0o600)
                    try:
                        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BaseException:
                        os.close(fd)
                        raise
            except (FileExistsError, BlockingIOError):
                if time.monotonic() >= deadline:
                    return False
                time.sleep(self.poll)
            else:
                self.fd = fd
                return True

    def release(self) -> None:
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None

    def __enter__(self) -> 'FileLock':
        if not self.acquire():
            raise TimeoutError(f'获取锁超时: {self.lock_path}')
        return self

    def __exit__(self, *exc) -> None:
        self.release()
