#!/usr/bin/env python3
"""
NetVA – Network Vulnerability Assessment Tool
Author: H.Altobi
GitHub: https://github.com/humood-sys
"""

import argparse
import sys
import json
from datetime import datetime

from core.discovery import discover_hosts
from core.ports import scan_ports


# --------------------
# ANSI Colors
# --------------------
class Colors:
    RED = "\033[91m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    RESET = "\033[0m"


# --------------------
# Risk Evaluation Logic
# --------------------
HIGH_RISK_PORTS = {23, 3389, 5900, 445, 3306, 5432}
MEDIUM_RISK_PORTS = {21, 22, 110, 143, 8080, 8443}


def calculate_risk(open_ports):
    ports = set(open_ports)

    if ports & HIGH_RISK_PORTS:
        return "HIGH"
    elif ports & MEDIUM_RISK_PORTS:
        return "MEDIUM"
    elif ports:
        return "LOW"
    else:
        return "LOW"


def colorize_risk(risk):
    if risk == "HIGH":
        return f"{Colors.RED}{risk}{Colors.RESET}"
    elif risk == "MEDIUM":
        return f"{Colors.YELLOW}{risk}{Colors.RESET}"
    elif risk == "LOW":
        return f"{Colors.GREEN}{risk}{Colors.RESET}"
    return risk


# --------------------
# Banner (Final)
# --------------------
def banner():
    print(r"""
🛡️  Net🔎VA – Network Vulnerability Assessment Tool
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

 _   _      _   _    ___
| \ | | ___| |_| |  / _ \
|  \| |/ _ \ __| | | |_| |
| |\  |  __/ |_| | |  _  |
|_| \_|\___|\__|_| |_| |_|

🔍 Defensive • ⚡ Fast • 📊 Insightful
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")


def parse_args():
    parser = argparse.ArgumentParser(
        prog="netva",
        description="NetVA - Network Vulnerability Assessment Tool",
        epilog="Educational and authorized use only"
    )

    subparsers = parser.add_subparsers(dest="command")

    scan_parser = subparsers.add_parser(
        "scan",
        help="Run a network vulnerability assessment"
    )

    scan_parser.add_argument(
        "--target",
        required=True,
        help="Target IP address or CIDR range (e.g. 192.168.1.0/24)"
    )

    scan_parser.add_argument(
        "--mode",
        choices=["quick", "standard"],
        default="quick",
        help="Scan mode (default: quick)"
    )

    scan_parser.add_argument(
        "--output",
        choices=["json", "txt"],
        default="txt",
        help="Output format (default: txt)"
    )

    return parser.parse_args()


def save_report(data, output_format):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"netva_report_{timestamp}.{output_format}"

    if output_format == "json":
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    else:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("NetVA Scan Report\n")
            f.write(f"Target: {data['target']}\n")
            f.write(f"Mode: {data['mode']}\n\n")

            for host in data["hosts"]:
                f.write(f"Host: {host['ip']}\n")
                f.write(f"Risk Level: {host['risk']}\n")
                if host["open_ports"]:
                    f.write(f"Open ports: {', '.join(map(str, host['open_ports']))}\n")
                else:
                    f.write("Open ports: None\n")
                f.write("\n")

    return filename


def main():
    banner()
    args = parse_args()

    if args.command != "scan":
        print("[-] No command provided. Use --help for usage information.")
        sys.exit(1)

    print(f"[+] Target    : {args.target}")
    print(f"[+] Scan mode : {args.mode}")
    print(f"[+] Output    : {args.output}")
    print("[+] Scan started...\n")

    report = {
        "target": args.target,
        "mode": args.mode,
        "hosts": []
    }

    # --------------------
    # Discovery Phase
    # --------------------
    try:
        hosts = discover_hosts(args.target)
    except Exception as e:
        print(f"[-] Discovery failed: {e}")
        sys.exit(1)

    if not hosts:
        print("[!] No active hosts detected")
        sys.exit(0)

    print(f"[+] Active hosts detected ({len(hosts)}):")
    for host in hosts:
        print(f" - {host}")

    # --------------------
    # Port Scan + Risk
    # --------------------
    total_hosts = len(hosts)
    print(f"\n[+] Port scanning phase ({total_hosts} hosts):\n")

    for idx, host in enumerate(hosts, start=1):
        print(f"[>] Scanning host {idx}/{total_hosts}: {host}")

        result = scan_ports(host, mode=args.mode)
        open_ports = result["open_ports"]
        risk = calculate_risk(open_ports)

        if open_ports:
            print("    Open ports:", ", ".join(map(str, open_ports)))
        else:
            print("    Open ports: None")

        print(f"    Risk level: {colorize_risk(risk)}")

        report["hosts"].append({
            "ip": host,
            "open_ports": open_ports,
            "risk": risk
        })

    filename = save_report(report, args.output)

    print("\n[✓] Scan completed successfully")
    print(f"[✓] Report saved to: {filename}")


if __name__ == "__main__":
    main()
