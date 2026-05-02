import socket
import time

target_ip = "127.0.0.1"

print(f"Simulating Port Scan against {target_ip}...")

# Scan ports quickly to trigger the >15 ports in 5 seconds rule
for port in range(1, 25):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.05)
        s.connect((target_ip, port))
        s.close()
    except Exception:
        pass
    time.sleep(0.01)

print("Port scan simulation complete.")
