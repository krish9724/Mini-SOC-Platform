import os
import time
import threading

class LogMonitor:
    def __init__(self, log_file, alert_callback):
        self.log_file = log_file
        self.alert_callback = alert_callback
        self.running = False
        self.thread = None
        
        # Create log file if it doesn't exist
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                f.write("Log Monitor Started\n")

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._tail_log, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False

    def _tail_log(self):
        with open(self.log_file, 'r') as f:
            # Go to the end of the file
            f.seek(0, os.SEEK_END)
            while self.running:
                line = f.readline()
                if not line:
                    time.sleep(0.1)
                    continue
                self._analyze_line(line.strip())

    def _analyze_line(self, line):
        line_lower = line.lower()
        if "error" in line_lower or "failed" in line_lower or "unauthorized" in line_lower:
            self.alert_callback({
                'type': 'Log Anomaly Detected',
                'source': 'System Log',
                'details': f'Suspicious log entry: {line[:50]}...',
                'severity': 'Medium',
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
            })
