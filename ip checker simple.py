import socket
import concurrent.futures
import ipaddress
from datetime import datetime

# -----------------------
# تنظیمات
# -----------------------
TARGET = input("inter ip:   ")
START_PORT = 1
END_PORT = 3389
TIMEOUT = 0.5



# -----------------------
# اسکن یک پورت
# -----------------------
def scan(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)

    try:
        result = s.connect_ex((TARGET, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            print(f"[OPEN ] {port:<5} {service}")
    finally:
        s.close()

# -----------------------
# شروع اسکن
# -----------------------
print("=" * 50)
print("Simple Port Checker")
print("=" * 50)
print("Target :", TARGET)
print("Started:", datetime.now())
print()

with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan, range(START_PORT, END_PORT + 1))

print("\nFinished:", datetime.now())