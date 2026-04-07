import socket
import ssl
import threading
import time

LISTEN_IP = '0.0.0.0' 
LISTEN_PORT = 8443

def fingerprint_logic(target_host):
    try:
        raw_s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        raw_s.settimeout(5)
        context = ssl.create_default_context()
        # Secure communication is mandatory [cite: 4, 8]
        secure_s = context.wrap_socket(raw_s, server_hostname=target_host)
        
        start_time = time.time()
        secure_s.connect((target_host, 443))
        
        # Manual HTTP protocol design 
        request = f"HEAD / HTTP/1.1\r\nHost: {target_host}\r\nConnection: close\r\n\r\n"
        secure_s.sendall(request.encode())
        
        response = secure_s.recv(4096).decode('utf-8', errors='ignore')
        latency = (time.time() - start_time) * 1000
        secure_s.close()

        banner = "Unknown"
        for line in response.split('\r\n'):
            if line.lower().startswith("server:"):
                banner = line.split(":", 1)[1].strip()
        
        return f"{banner} ({latency:.2f}ms)"
    except Exception as e:
        return f"Error: {str(e)}"

def handle_client(conn, addr):
    print(f"[+] Session started with {addr}")
    try:
        while True: # Keep connection open for multiple requests
            data = conn.recv(1024).decode().strip()
            if not data or data.lower() == 'exit':
                break
            
            print(f"[*] Request from {addr}: {data}")
            result = fingerprint_logic(data)
            conn.sendall(f"{result}\n".encode())
    except ConnectionResetError:
        print(f"[!] {addr} disconnected abruptly (Edge case handled) ")
    finally:
        conn.close()
        print(f"[-] Session closed with {addr}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((LISTEN_IP, LISTEN_PORT))
    server.listen(10) # Increased backlog for scalability 
    print(f"[*] Fingerprinting Server Online on {LISTEN_IP}:{LISTEN_PORT}")

    while True:
        conn, addr = server.accept()
        # Concurrency via threading [cite: 8, 13]
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.daemon = True
        thread.start()

if __name__ == "__main__":
    start_server()