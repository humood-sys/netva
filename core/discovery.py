"""
NetVA - Network Discovery Module
Author: H.Altobi

Threaded, safe, cross-platform host discovery logic.
"""

import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


COMMON_PORTS = [
    21, 22, 23, 25, 53,
    80, 110, 135, 139, 143,
    443, 445, 3306, 3389,
    5432, 5900, 8080, 8443
]


def is_host_up(host, timeout=1):
    socket.setdefaulttimeout(timeout)

    for port in COMMON_PORTS:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex((str(host), port))
            sock.close()

            if result == 0:
                return True
        except Exception:
            continue

    return False


def discover_hosts(target, max_threads=50):
    try:
        network = ipaddress.ip_network(target, strict=False)
    except ValueError:
        raise ValueError("Invalid target format. Use IP or CIDR notation.")

    active_hosts = []

    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = {
            executor.submit(is_host_up, host): str(host)
            for host in network.hosts()
        }

        for future in as_completed(futures):
            host = futures[future]
            try:
                if future.result():
                    active_hosts.append(host)
            except Exception:
                pass

    return active_hosts


if __name__ == "__main__":
    print(discover_hosts("127.0.0.1/32"))