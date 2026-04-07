import threading
import time
from fingerprint import grab_https_banner, identify_server

# Performance Evaluation & Scalability Test [cite: 13, 23]
def test_target(host):
    start_time = time.time()
    raw_banner = grab_https_banner(host)
    latency = (time.time() - start_time) * 1000 # Measurement in ms 
    
    server_info = identify_server(raw_banner)
    print(f"[+] {host:15} | {server_info:30} | Latency: {latency:7.2f}ms")

def main():
    # Realistic conditions: multiple concurrent clients/targets 
    targets = [
        "google.com", "bing.com", "github.com", 
        "microsoft.com", "openai.com", "yahoo.com"
    ]
    
    print("-" * 70)
    print(f"{'Target Host':15} | {'Identification':30} | {'Latency'}")
    print("-" * 70)

    threads = []
    for target in targets:
        # Demonstrate concurrency using threading [cite: 4, 8, 13]
        t = threading.Thread(target=test_target, args=(target,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
        
    print("-" * 70)
    print("[*] Scalability test complete. All concurrent threads resolved.")

if __name__ == "__main__":
    main()