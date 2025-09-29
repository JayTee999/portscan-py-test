import socket

def scan_port(host, port, timeout=0.5):
    """Try to connect to a host:port. Returns True if open, False otherwise."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            return result == 0
    except Exception:
        return False

def main():
    print("=== Simple Python Port Scanner ===")
    host = input("Target host (IP or domain): ").strip()
    try:
        start_port = int(input("Start port: ").strip())
        end_port = int(input("End port: ").strip())
    except ValueError:
        print("Port numbers must be integers.")
        return
    print(f"Scanning ports {start_port}-{end_port} on {host}...\n")
    open_ports = []
    for port in range(start_port, end_port+1):
        if scan_port(host, port):
            print(f"Port {port}: OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port}: closed")
    print("\nScan complete.")
    if open_ports:
        print(f"Open ports: {open_ports}")
    else:
        print("No open ports found.")

if __name__ == "__main__":
    main()