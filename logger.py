import json
from datetime import datetime
from pathlib import Path

# ✅ FIX: Path instead of path
LOG_PATH = Path("logs/system_log.json")

# ✅ FIX: proper folder creation
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)


def append_log(entry):
    """
    Appends log as JSON lines (safe & scalable)
    """
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def make_entry(cpu, ram, disk, down_bps, up_bps):
    return {
        "time": datetime.utcnow().isoformat() + "Z",
        "cpu_usage": cpu,
        "ram_usage": ram,
        "disk_usage": disk,
        "download_bps": down_bps,
        "upload_bps": up_bps
    }