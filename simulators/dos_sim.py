import socket
import time

target_ip = "127.0.0.1"
target_port = 5000

print(f"Simulating DoS attack against {target_ip}:{target_port}...")

# Send 100 packets quickly to trigger the >50 packets in 5s rule
for i in range(100):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # UDP is faster for DoS sim
        s.sendto(b"DOS_SIMULATION_PAYLOAD", (target_ip, target_port))
        s.close()
    except Exception:
        pass
    time.sleep(0.01)

print("DoS simulation complete.")
