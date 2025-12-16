import os, json, time
from datetime import datetime
from app.core.config import settings

class Logger:
    def __init__(self, name: str):
        self.name = name
        os.makedirs(settings.LOG_DIR, exist_ok=True)

    def _write(self, level: str, msg: str, **kw):
        rec = {
            "ts": datetime.utcnow().isoformat() + "Z",
            "logger": self.name,
            "level": level,
            "msg": msg,
            **kw
        }
        path = os.path.join(settings.LOG_DIR, f"{self.name}.log.jsonl")
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def info(self, msg: str, **kw): self._write("INFO", msg, **kw)
    def warn(self, msg: str, **kw): self._write("WARN", msg, **kw)
    def error(self, msg: str, **kw): self._write("ERROR", msg, **kw)

def get_logger(name: str) -> Logger:
    return Logger(name)
