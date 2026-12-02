from datetime import datetime
from pathlib import Path


class AuditLogger:
    """Yapılan tüm kimlik ve yetki atama işlemlerini zaman damgalı olarak kaydeder."""

    def __init__(self, log_file: Path):
        self.log_file = log_file
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

    def record(self, event_type: str, target_user: str, detail: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] [{event_type}] User={target_user} | {detail}\n"
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(entry)
