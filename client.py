import socket
import time

SERVER_IP = '10.181.84.174' # Update to your Server's IP
PORT = 8443

def stress_test(target, count):
    """Deliverable 2: Scalability and Performance Evaluation """
    print(f"--- Starting Stress Test: {count} requests for {target} ---")
    latencies = []
    
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((SERVER_IP, PORT))
        
        for i in range(count):
            start = time.time()
            client.sendall(target.encode())
            response = client.recv(4096).decode()
            end = time.time()
            
            latencies.append((end - start) * 1000)
            print(f"Request {i+1}: {response.strip()}")
        
        avg_lat = sum(latencies) / len(latencies)
        print(f"\n--- Performance Summary ---")
        print(f"Average Round-Trip Latency: {avg_lat:.2f}ms")
        client.close()
    except Exception as e:
        print(f"[!] Test Failed: {e}")

def manual_mode():
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((SERVER_IP, PORT))
        print("[+] Connected to Server. Type 'exit' to quit.")
        
        while True:
            target = input("Enter domain: ")
            client.sendall(target.encode())
            if target.lower() == 'exit': break
            
            response = client.recv(4096).decode()
            print(f"Response: {response}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    mode = input("Select Mode: (1) Manual (2) Stress Test: ")
    if mode == '2':
        domain = input("Domain to test: ")
        num = int(input("Number of requests: "))
        stress_test(domain, num)
    else:
        manual_mode()