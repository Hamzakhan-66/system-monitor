import psutil
import time
import os
import shutil


def get_cpu_usage():
    return psutil.cpu_percent(interval=0.5)


def get_ram_usage():
    v = psutil.virtual_memory()
    return v.percent


def get_disk_usage(path='/'):
    d = psutil.disk_usage(path)
    return d.percent


def get_network_io():
    return psutil.net_io_counters()


def calc_speed(prev, curr, elapsed_seconds):
    down_bytes = curr.bytes_recv - prev.bytes_recv
    up_bytes = curr.bytes_sent - prev.bytes_sent

    down_bps = down_bytes / elapsed_seconds
    up_bps = up_bytes / elapsed_seconds

    return down_bps, up_bps


def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


def ascii_bar(percentage, width=30):
    filled = int((percentage / 100) * width)
    bar = '█' * filled + '-' * (width - filled)
    return f"[{bar}] {percentage:.1f}%"


# ✅ ADDED: ALERT SYSTEM (FIXED)
def check_alerts(cpu, ram, disk):
    alerts = []

    if cpu > 80:
        alerts.append("⚠ CPU high")

    if ram > 80:
        alerts.append("⚠ RAM high")

    if disk > 90:
        alerts.append("⚠ Disk high")

    return alerts