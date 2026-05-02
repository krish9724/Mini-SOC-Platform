import requests

print("Simulating a suspicious log entry via helper endpoint...")
try:
    res = requests.get("http://127.0.0.1:5000/api/trigger_log_error")
    if res.status_code == 200:
        print("Log anomaly triggered successfully.")
    else:
        print("Failed to trigger.")
except Exception as e:
    print(f"Error: {e}")
