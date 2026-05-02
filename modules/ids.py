import time

class IDS:
    def __init__(self, alert_callback):
        self.alert_callback = alert_callback
        # Simple memory for rate limiting
        self.ip_traffic = {} # IP: [(timestamp, port), ...]
        
        # Thresholds
        self.DOS_THRESHOLD = 50 # packets per 5 seconds
        self.PORT_SCAN_THRESHOLD = 15 # distinct ports per 5 seconds
        
    def analyze_packet(self, packet_info):
        src_ip = packet_info.get("src_ip")
        dst_port = packet_info.get("dst_port")
        
        if not src_ip:
            return
            
        current_time = time.time()
        
        if src_ip not in self.ip_traffic:
            self.ip_traffic[src_ip] = []
            
        self.ip_traffic[src_ip].append({'time': current_time, 'port': dst_port})
        
        # Clean up old packets (older than 5 seconds)
        self.ip_traffic[src_ip] = [p for p in self.ip_traffic[src_ip] if current_time - p['time'] < 5]
        
        recent_packets = self.ip_traffic[src_ip]
        packet_count = len(recent_packets)
        distinct_ports = len(set(p['port'] for p in recent_packets if p['port']))
        
        if packet_count > self.DOS_THRESHOLD:
            self.alert_callback({
                'type': 'DoS Attack Detected',
                'source': src_ip,
                'details': f'{packet_count} packets in 5 seconds',
                'severity': 'High',
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
            })
            # Clear to avoid alert spamming
            self.ip_traffic[src_ip] = []
            
        elif distinct_ports > self.PORT_SCAN_THRESHOLD:
            self.alert_callback({
                'type': 'Port Scanning Detected',
                'source': src_ip,
                'details': f'Scanned {distinct_ports} distinct ports in 5 seconds',
                'severity': 'Medium',
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
            })
            self.ip_traffic[src_ip] = []
