🛡️ NetVA – Network Vulnerability Assessment Tool

NetVA is a lightweight, defensive Network Vulnerability Assessment tool designed to provide clear visibility into network exposure without relying on ICMP (ping).

It focuses on real‑world usability, making it suitable for labs, small environments, and educational security assessments.

NetVA runs on Windows, Linux, and macOS and does not require Kali Linux or administrator/root privileges.

✨ Key Features

🔵 Host Discovery without ICMPDetects live hosts using TCP-based probing, effective even when ping is blocked.

🔵 TCP Port ScanningIdentifies commonly exposed services using safe TCP connect scans.

⚠️ Risk ClassificationAutomatically categorizes exposure levels as LOW, MEDIUM, or HIGH based on detected services.

🎨 Clean CLI ExperienceColor-coded risk levels, clear progress output, and a readable banner.

📝 Report GenerationExport results in TXT or JSON format with timestamps.

🖥️ Cross-PlatformWorks on Windows, Linux, and macOS without special privileges.

📦 Installation

NetVA is installed by cloning the repository and running it directly with Python.

Windows

git clone https://github.com/humood-sys/netva.git
cd netva
pip install -r requirements.txt

Linux / macOS

git clone https://github.com/humood-sys/netva.git
cd netva
pip3 install -r requirements.txt

🚀 Usage

NetVA can be executed directly from source after cloning the repository.

Basic Scan

python netva.py scan --target 192.168.1.0/24

Scan Modes

quick (default): common high-value ports

standard: extended port coverage

python netva.py scan --target 192.168.1.0/24 --mode standard

Output Formats

python netva.py scan --target 192.168.1.0/24 --output json

Available formats:

txt

json

📊 Example Output

[>] Scanning host 1/2: 192.168.1.101
    Open ports: 445, 3389
    Risk level: HIGH

🧠 Design Philosophy

NetVA is intentionally designed as a defensive assessment tool:

No exploitation features

No intrusive payloads

Focus on visibility, not attack automation

This makes it suitable for:

Security learning environments

Blue team labs

Network hygiene checks

⚠️ Disclaimer

NetVA performs non‑intrusive network assessment only and does not include exploitation or attack capabilities.

This tool is intended for educational and authorized use only.

Only scan networks and systems you own or have explicit permission to assess.

👤 Author

H.Altobi

GitHub: https://github.com/humood-sys

