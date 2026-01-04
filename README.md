# 🛡️ NetVA – Network Vulnerability Assessment Tool

NetVA is a lightweight, defensive **Network Vulnerability Assessment** tool designed to provide clear visibility into network exposure without relying on ICMP (ping).

It focuses on real-world usability, making it suitable for labs, small environments, and educational security assessments.

NetVA runs on **Windows, Linux, and macOS** and does **not require Kali Linux or administrator/root privileges**.

---

## ✨ Key Features

- 🔵 **Host Discovery without ICMP**  
  Detects live hosts using TCP-based probing, even when ping is blocked.

- 🔵 **TCP Port Scanning**  
  Identifies commonly exposed services using safe TCP connect scans.

- ⚠️ **Risk Classification**  
  Automatically classifies exposure levels as **LOW**, **MEDIUM**, or **HIGH**.

- 🎨 **Clean CLI Experience**  
  Color-coded output, clear progress display, and readable banner.

- 📝 **Report Generation**  
  Export results in **TXT** or **JSON** format with timestamps.

- 🖥️ **Cross-Platform**  
  Works on Windows, Linux, and macOS without special privileges.

---

## 📦 Installation

NetVA can be installed **with or without Git**.

---

## 🪟 Windows Installation & Usage

### Option 1: Download ZIP (No Git Required)

1. Go to:
   https://github.com/humood-sys/netva
2. Click **Code → Download ZIP**
3. Extract the files
4. Open **PowerShell** inside the extracted folder
5. Install dependencies:
```powershell
pip install -r requirements.txt

🐧 Linux Installation & Usage:
git clone https://github.com/humood-sys/netva.git
cd netva
pip3 install -r requirements.txt
python3 netva.py scan --target 192.168.1.0/24

🍎 macOS Installation & Usage:
git clone https://github.com/humood-sys/netva.git
cd netva
pip3 install -r requirements.txt
python3 netva.py scan --target 192.168.1.0/24

Scan Modes:
quick (default): common high-value ports
standard: extended port coverage
python netva.py scan --target 192.168.1.0/24 --mode standard

Output Formats:
python netva.py scan --target 192.168.1.0/24 --output json

Available formats:
txt
json


⚠️ Disclaimer

NetVA performs non‑intrusive network assessment only and does not include exploitation or attack capabilities.

This tool is intended for educational and authorized use only.

Only scan networks and systems you own or have explicit permission to assess.

👤 Author

H.Altobi

GitHub: https://github.com/humood-sys

