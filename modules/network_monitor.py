import threading
from scapy.all import sniff, IP, TCP, UDP

class NetworkMonitor:
    def __init__(self, packet_callback, ids_engine):
        self.packet_callback = packet_callback
        self.ids_engine = ids_engine
        self.running = False
        self.thread = None

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._sniff_loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False

    def _sniff_loop(self):
        # Sniff network traffic
        sniff(prn=self._process_packet, store=False, stop_filter=lambda p: not self.running)

    def _process_packet(self, packet):
        if IP in packet:
            src_ip = packet[IP].src
            dst_ip = packet[IP].dst
            protocol = packet[IP].proto
            length = len(packet)
            
            dst_port = None
            if TCP in packet:
                dst_port = packet[TCP].dport
                protocol_name = "TCP"
            elif UDP in packet:
                dst_port = packet[UDP].dport
                protocol_name = "UDP"
            else:
                protocol_name = str(protocol)
                
            packet_info = {
                "src_ip": src_ip,
                "dst_ip": dst_ip,
                "protocol": protocol_name,
                "dst_port": dst_port,
                "length": length
            }
            
            # Send to dashboard via callback
            self.packet_callback(packet_info)
            
            # Send to IDS
            self.ids_engine.analyze_packet(packet_info)
