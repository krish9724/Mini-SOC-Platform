# Using default threading

from flask import Flask, render_template, request, jsonify, send_file
from flask_socketio import SocketIO
from werkzeug.utils import secure_filename
import os

from modules.network_monitor import NetworkMonitor
from modules.ids import IDS
from modules.scanner import WebScanner
from modules.logger import LogMonitor
from modules.secure_transfer import SecureTransfer

app = Flask(__name__)
app.config['SECRET_KEY'] = 'soc_secret_key'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Initialize modules
ids_engine = IDS(
    alert_callback=lambda alert: socketio.emit('new_alert', alert)
)

network_monitor = NetworkMonitor(
    packet_callback=lambda pkt: socketio.emit('new_packet', pkt),
    ids_engine=ids_engine
)

scanner = WebScanner()

log_monitor = LogMonitor(
    log_file='app.log',
    alert_callback=lambda alert: socketio.emit('new_alert', alert)
)

secure_transfer = SecureTransfer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/scan', methods=['POST'])
def run_scan():
    data = request.json
    url = data.get('url')
    if not url:
        return jsonify({"error": "URL is required"}), 400
    results = scanner.scan(url)
    return jsonify({"results": results})

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    filename = secure_filename(file.filename)
    file_data = file.read()
    
    # Encrypt and save
    encrypted_path = secure_transfer.encrypt_and_save(filename, file_data)
    
    return jsonify({
        "message": "File encrypted and uploaded successfully",
        "encrypted_file": encrypted_path
    })

@app.route('/api/download/<filename>')
def download_file(filename):
    filepath = os.path.join(secure_transfer.upload_dir, filename)
    if not os.path.exists(filepath):
        return jsonify({"error": "File not found"}), 404
        
    # Decrypt and send
    try:
        decrypted_data = secure_transfer.decrypt_file(filepath)
        # For simplicity, we save it temporarily to send
        temp_path = filepath + ".dec"
        with open(temp_path, "wb") as f:
            f.write(decrypted_data)
        return send_file(temp_path, as_attachment=True, download_name=filename.replace('.enc', ''))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/trigger_log_error', methods=['GET'])
def trigger_log():
    # Helper endpoint to simulate writing a suspicious log
    with open('app.log', 'a') as f:
        f.write("ERROR: Unauthorized access attempt detected from 192.168.1.50\n")
    return jsonify({"status": "Suspicious log entry written"})

if __name__ == '__main__':
    # Start background monitors
    network_monitor.start()
    log_monitor.start()
    print("SOC Platform started on http://127.0.0.1:5000")
    try:
        socketio.run(app, debug=True, host='0.0.0.0', port=5000, allow_unsafe_werkzeug=True)
    except KeyboardInterrupt:
        print("Stopping SOC Platform...")
        network_monitor.stop()
        log_monitor.stop()
