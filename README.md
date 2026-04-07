# Web Server Fingerprinting Tool - Jackfruit Mini Project

## Project Overview
This project is a secure, multi-threaded network diagnostic tool developed for the **CN Jackfruit Mini Project**. The primary objective is to design and implement a networked application using low-level socket programming to identify remote web server types and versions (fingerprinting) through banner grabbing.

The system is built to demonstrate:
* **TCP Socket Communication**: Direct handling of socket creation, binding, and data transmission.
* **Mandatory SSL/TLS**: Secure communication for all data exchanges using Python's `ssl` module.
* **Concurrency**: A multi-threaded server capable of handling multiple concurrent clients.
* **Performance Evaluation**: Real-time latency measurement and scalability testing.

---

## System Architecture
The application follows a **Client-Server Architecture** designed for distributed network environments:
1. **Fingerprinting Server**: Acts as the central engine. It listens for incoming TCP connections from clients and spawns a new thread for every request.
2. **Secure Fingerprinter**: The server uses SSL-wrapped sockets to connect to external web targets (e.g., Google, Bing) to grab service banners securely.
3. **Remote Client**: A command-line interface that allows users to send target domains to the server and receive identification results.

---

## Showcasing Results

### **1. Real-Time Identification**
Our tool successfully identifies various server technologies by parsing manual HTTP HEAD requests.
![Identification Demo](./testing.png)

### **2. Performance & Scalability Testing**
The following capture demonstrates the **Stress Test** mode, executing multiple concurrent requests to evaluate system stability and average round-trip latency.
![Performance Evaluation](./stress.jpeg)

---

## Features & Implementation Details
* **Low-Level Sockets**: Implemented using `socket.socket` and `socket.connect` without high-level frameworks.
* **Security**: SSL/TLS implementation is mandatory for all control and data exchanges.
* **Banner Grabbing Logic**: Custom application-layer protocol using `HEAD` requests to identify server types.
* **Error Handling**: Robust handling for abrupt client disconnections and timeouts.

---

## Performance Metrics
Based on our scalability testing (Deliverable 2), the system achieved the following:
* **Average Latency**: ~596.25ms (including SSL handshake and remote processing).
* **Throughput**: Successfully handled high-rate concurrent requests.
* **Accuracy**: High precision in identifying servers broadcasting standard headers (e.g., GWS, Kestrel).

---

## Project Structure
```text
.
├── server.py         # Main multi-threaded server
├── client.py         # Client with Stress Test mode
├── fingerprint.py    # Core identification logic
├── gitingore         # Gitignore for the project
├── README.md         # Project documentation
├── stress.jpeg       # Stress testing picture
├── testing.png       # Test.py output screenshot
└── test.py           # Scalability testing script
```

## Setup & Usage

### **Prerequisites**
* Python 3.x
* Network access between the Server and Client machines

### **Running the Project**
1. **Start the Server**:
   ```bash
   python3 src/server_new.py
   ```
2. **Run the Client**:
   ```bash
   python3 src/client_new.py
   ```
   * Select **Mode 1** for manual identification.
   * Select **Mode 2** for the Performance/Stress Test.

---



