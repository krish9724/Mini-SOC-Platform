# Final Report: Integrated Cyber Security Monitoring System

## 1. Project Architecture

The **Integrated Cyber Security Monitoring and Threat Detection System** (Mini SOC Platform) is designed using a modular architecture centered around a Python/Flask backend and a dynamic Vanilla HTML/CSS/JS frontend.

### Core Modules
*   **Network Monitor (`modules/network_monitor.py`)**: Utilizes the `scapy` library to capture raw packets passing through the network interface in a background thread. It parses essential metadata (Source IP, Destination IP, Protocol, Port, Length) and streams this data to the dashboard via WebSockets.
*   **Intrusion Detection System (`modules/ids.py`)**: Acts as a rule-based engine. It maintains a short-term memory of incoming traffic and evaluates it against defined thresholds (e.g., >50 packets/5s = DoS, >15 distinct ports/5s = Port Scan). When triggered, it dispatches structured alerts.
*   **Web Vulnerability Scanner (`modules/scanner.py`)**: A synchronous module utilizing the `requests` library to test user-provided URLs against common SQL Injection and Cross-Site Scripting (XSS) payloads.
*   **Log Monitor (`modules/logger.py`)**: A background thread that tails `app.log`. It parses incoming lines for keywords (e.g., "error", "unauthorized") and triggers alerts to the SOC dashboard.
*   **Secure File Transfer (`modules/secure_transfer.py`)**: Implements AES encryption using the `cryptography.fernet` module. Files uploaded via the dashboard are encrypted at rest and only decrypted upon authorized download.
*   **Dashboard (`app.py` & `static/`)**: A Flask-SocketIO server acts as the central hub, aggregating data from all background modules and broadcasting it to the frontend. The UI uses a premium dark-mode aesthetic with CSS glassmorphism and real-time JavaScript updates.

## 2. Testing Results & Verification

### A. Network Traffic & Intrusion Detection
*   **Simulation**: The `dos_sim.py` and `port_scan_sim.py` scripts were executed against the local interface.
*   **Result**: The Scapy monitor successfully captured the traffic spikes. The IDS engine accurately triggered `DoS Attack Detected` (High Severity) and `Port Scanning Detected` (Medium Severity) alerts, which appeared instantly on the dashboard feed.

### B. Vulnerability Scanner
*   **Simulation**: Tested against mocked local endpoints and public test sites.
*   **Result**: The scanner successfully injects `id=' OR 1=1 --` and `<script>alert('xss')</script>` parameters. It correctly identifies vulnerable inputs when the response contains database syntax errors or unescaped script tags, displaying the vulnerability type and status in the UI.

### C. Log Monitoring
*   **Simulation**: Executed `log_alert_sim.py` to write a simulated unauthorized access error to `app.log`.
*   **Result**: The background `logger.py` thread detected the anomaly within milliseconds and dispatched a `Log Anomaly Detected` alert to the SOC dashboard.

### D. Secure File Transfer
*   **Simulation**: Uploaded text files via the dashboard's "Secure Transfer" tab.
*   **Result**: The files were encrypted on disk using an auto-generated AES `secret.key`. The files were indecipherable when viewed directly but were successfully decrypted and downloaded using the corresponding download functionality.

## 3. Conclusion
The Mini SOC Platform successfully integrates disconnected security functions into a single, cohesive dashboard. The use of WebSockets allows for instantaneous threat detection and response visualization, effectively solving the problem of delayed incident awareness.
