// Tab Switching
function switchTab(tabId) {
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('.sidebar nav li').forEach(el => el.classList.remove('active'));
    
    document.getElementById(tabId).classList.add('active');
    event.currentTarget.classList.add('active');
}

// Socket.io Connection
const socket = io();

// Stats counters
let pps = 0;
let alertCount = 0;

setInterval(() => {
    document.getElementById('pps-value').innerText = pps;
    pps = 0; // reset every second
}, 1000);

socket.on('new_packet', (packet) => {
    pps++;
    const tbody = document.querySelector('#traffic-table tbody');
    const row = document.createElement('tr');
    row.innerHTML = `
        <td>${packet.src_ip}</td>
        <td>${packet.dst_ip}</td>
        <td>${packet.protocol}</td>
        <td>${packet.dst_port || '-'}</td>
        <td>${packet.length} B</td>
    `;
    tbody.prepend(row);
    
    // Keep only last 20 rows
    if (tbody.children.length > 20) {
        tbody.lastElementChild.remove();
    }
});

socket.on('new_alert', (alert) => {
    alertCount++;
    document.getElementById('alert-count').innerText = alertCount;
    
    const list = document.getElementById('alerts-list');
    const li = document.createElement('li');
    li.className = `severity-${alert.severity}`;
    li.innerHTML = `
        <div class="alert-header">
            <span>${alert.type}</span>
            <span class="alert-time">${alert.timestamp}</span>
        </div>
        <div class="alert-source">Source: ${alert.source}</div>
        <div class="alert-details">${alert.details}</div>
    `;
    list.prepend(li);
    
    // Keep last 50 alerts
    if (list.children.length > 50) {
        list.lastElementChild.remove();
    }
});

// Scanner Logic
async function runScan() {
    const url = document.getElementById('scan-url').value;
    const resultsContainer = document.getElementById('scan-results');
    
    if (!url) {
        resultsContainer.innerHTML = '<p class="vuln-danger">Please enter a URL.</p>';
        return;
    }
    
    resultsContainer.innerHTML = '<p>Scanning... Please wait.</p>';
    
    try {
        const response = await fetch('/api/scan', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url })
        });
        const data = await response.json();
        
        if (data.error) {
            resultsContainer.innerHTML = `<p class="vuln-danger">Error: ${data.error}</p>`;
            return;
        }
        
        let html = '';
        data.results.forEach(res => {
            if (res.error) {
                html += `<div class="vuln-item vuln-danger">Error: ${res.error}</div>`;
            } else {
                const colorClass = res.status === 'Vulnerable' ? 'vuln-danger' : 'vuln-safe';
                html += `<div class="vuln-item">
                    <strong>${res.type}</strong>: <span class="${colorClass}">${res.status}</span>
                    ${res.url ? `<br><small>${res.url}</small>` : ''}
                </div>`;
            }
        });
        resultsContainer.innerHTML = html;
        
    } catch (err) {
        resultsContainer.innerHTML = `<p class="vuln-danger">Request failed: ${err.message}</p>`;
    }
}

// File Upload Logic
document.getElementById('upload-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const fileInput = document.getElementById('file-input');
    const resultsContainer = document.getElementById('transfer-results');
    
    if (fileInput.files.length === 0) return;
    
    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    
    resultsContainer.innerHTML = '<p>Encrypting and Uploading...</p>';
    
    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();
        
        if (data.error) {
            resultsContainer.innerHTML = `<p class="vuln-danger">Error: ${data.error}</p>`;
        } else {
            const filename = data.encrypted_file.split('\\').pop().split('/').pop();
            resultsContainer.innerHTML = `
                <p class="vuln-safe">Success: ${data.message}</p>
                <p>Saved as: ${filename}</p>
                <a href="/api/download/${filename}" class="btn-primary" style="display:inline-block; margin-top:10px; text-decoration:none;">Download & Decrypt</a>
            `;
        }
    } catch (err) {
        resultsContainer.innerHTML = `<p class="vuln-danger">Upload failed: ${err.message}</p>`;
    }
});
