from utils import clear_console, ascii_bar,get_cpu_usage, get_ram_usage, get_disk_usage
clear_console()
print("System HEALTH Monitor")
cpu = get_cpu_usage()
ram = get_ram_usage()
disk = get_disk_usage()
print(f"CPU Usage: {ascii_bar(cpu)}")
print(f"RAM Usage: {ascii_bar(ram)}")
print(f"Disk Usage: {ascii_bar(disk)}")

from config import CPU_THRESHOLD, RAM_THRESHOLD, DISK_THRESHOLD

def check_alerts(cpu, ram, disk):
    alerts = []
    if cpu > CPU_THRESHOLD:
        alerts.append(f"High CPU : {cpu:.1f}%")
    if ram > RAM_THRESHOLD:
        alerts.append(f"High RAM : {ram:.1f}%")
    if disk > DISK_THRESHOLD:
        alerts.append(f"Low Disk Free: {disk:.1f}%")
    return alerts

import time
from utils import get_cpu_usage, get_ram_usage, get_disk_usage, get_network_io, calc_speed, clear_console, ascii_bar, check_alerts
from logger import append_log, make_entry

SAMPLE_INTERVAL = 1.0  # seconds

def main():
    prev_net = get_network_io()
    try:
        while True:
            t0 = time.time()
            cpu = get_cpu_usage()
            ram = get_ram_usage()
            disk = get_disk_usage()

            time.sleep(0.1)  # small delay to ensure accurate network reading
            curr_net = get_network_io()
            elapsed = time.time() - t0
            down_bps, up_bps = calc_speed(prev_net, curr_net, elapsed)
            prev_net = curr_net

            clear_console()
            print("System HEALTH Monitor")
            print("CPU :", ascii_bar(cpu))
            print("RAM :", ascii_bar(ram))
            print("DISK:", ascii_bar(disk))
            print(f"Download Speed: {down_bps/1024:.1f} KB/s Up: {up_bps/1024:.1f} KB/s")

            alerts = check_alerts(cpu, ram, disk)
            if alerts:
                print("\nALERTS:")
                for alert in alerts:
                    print(alert)

            entry = make_entry(cpu, ram, disk, down_bps, up_bps)
            append_log(entry)

            time_to_sleep = SAMPLE_INTERVAL - (time.time() - t0)
            if time_to_sleep > 0:
                time.sleep(time_to_sleep)
    except KeyboardInterrupt:
        print("\nExiting monitor.")