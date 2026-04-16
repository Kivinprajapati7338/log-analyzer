import re

log_file = "auth.log"
ip_count = {}

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            ip = re.findall(r'\d+\.\d+\.\d+\.\d+', line)[0]
            ip_count[ip] = ip_count.get(ip, 0) + 1

for ip, count in ip_count.items():
    if count > 3:
        print(f"[ALERT] Brute force from {ip} ({count} attempts)")
