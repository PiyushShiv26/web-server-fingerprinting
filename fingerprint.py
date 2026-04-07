import socket
import ssl

def grab_https_banner(host, port=443):
    try:
        context = ssl.create_default_context()
        # Use low-level socket directly as required [cite: 7]
        raw_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        raw_sock.settimeout(5)
        
        secure_sock = context.wrap_socket(raw_sock, server_hostname=host)
        secure_sock.connect((host, port))

        # Adding User-Agent helps bypass security filters that return 'Unknown'
        request = f"HEAD / HTTP/1.1\r\nHost: {host}\r\nUser-Agent: FingerprintTool/1.0\r\nConnection: close\r\n\r\n"
        secure_sock.sendall(request.encode())

        banner = secure_sock.recv(4096).decode(errors="ignore")
        secure_sock.close()
        return banner
    except Exception as e:
        return f"Connection Error: {str(e)}"

def identify_server(banner):
    # Looking for 'Server:' header specifically
    for line in banner.split('\r\n'):
        if line.lower().startswith("server:"):
            server_type = line.split(":", 1)[1].strip()
            return f"Identified: {server_type}"
    
    # Fallback to keyword search 
    if "Apache" in banner: return "Apache Web Server"
    elif "nginx" in banner: return "Nginx Web Server"
    elif "gws" in banner: return "Google Web Server"
    return "Unknown/Hidden Server"