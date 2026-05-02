# Integrated Cyber Security Monitoring and Threat Detection System (Mini SOC Platform)

A centralized Security Operations Center (SOC) platform designed to monitor network traffic, detect common cyber attacks, scan web applications for vulnerabilities, and provide secure file transfer—all in real-time.

## Features

*   **Network Traffic Monitoring**: Captures and analyzes network packets in real-time.
*   **Intrusion Detection System (IDS)**: Rule-based engine that detects DoS attacks and port scanning.
*   **Web Vulnerability Scanner**: Tests URLs for basic SQL Injection and Cross-Site Scripting (XSS) vulnerabilities.
*   **Log Monitoring**: Tails application logs to trigger alerts on suspicious anomalies.
*   **Secure File Transfer**: Encrypts and decrypts files via AES cryptography.
*   **Centralized Dashboard**: A premium, real-time visual interface for all SOC metrics and alerts.

## Technologies Used

*   **Backend**: Python, Flask, Flask-SocketIO, Scapy, Cryptography
*   **Frontend**: Vanilla HTML/CSS/JS, WebSockets

## Setup Instructions

1.  Clone the repository:
    ```bash
    git clone https://github.com/krish9724/Mini-SOC-Platform.git
    cd Mini-SOC-Platform
    ```
2.  Create and activate a virtual environment:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```
3.  Install dependencies:
    ```bash
    pip install flask scapy flask-socketio cryptography requests
    ```
4.  Run the application (requires Administrator/root privileges for packet sniffing):
    ```bash
    python app.py
    ```
5.  Access the dashboard at `http://127.0.0.1:5000/`.

## Team Members

This project was built by:
*   **Bhargavi**
*   **Krish**
*   **Himanshu**
*   **Brij**
*   **Aayush**
