"""
NetVA - Port Scanning Module
Author: H.Altobi

Threaded TCP port scanning logic.
"""

import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


QUICK_PORTS = [
    21, 22, 23, 25, 53,
    80, 110, 139, 143,
    443, 445, 3389
]

STANDARD_PORTS = [
    21, 22, 23, 25, 53,
    80, 110, 135, 139, 143,
    443, 445, 3306, 3389,
    5432, 5900, 8080, 8443
]


def scan_port(host, port, timeout=1):
    try:
        socket.setdefaulttimeout(timeout)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except Exception:
        return False


def scan_ports(host, mode="standard", max_threads=20):
    ports = QUICK_PORTS if mode == "quick" else STANDARD_PORTS
    open_ports = []

    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = {
            executor.submit(scan_port, host, port): port
            for port in ports
        }

        for future in as_completed(futures):
            port = futures[future]
            try:
                if future.result():
                    open_ports.append(port)
            except Exception:
                pass

    return {
        "host": host,
        "open_ports": sorted(open_ports)
    }


if __name__ == "__main__":
    print(scan_ports("127.0.0.1"))