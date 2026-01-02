🛡️ RZ‑NetGuard

Advanced Network Security Scanner
Device Discovery • Port Scanning • Threat Assessment

Author: Rzaeen
Version: v1.6

Overview

RZ‑NetGuard is a Python‑based defensive security tool designed for home and small networks.
It discovers active devices, identifies open TCP ports, performs smart step‑by‑step Nmap scans, and highlights potential security risks.

⚠️ Authorized and defensive use only.

Features

Automatic network discovery & device identification

Open TCP port detection

Smart step‑by‑step Nmap scanning:

Ping Scan

Fast Scan

TCP SYN Scan

OS Detection

Service Detection

Vulnerability Scripts

OS & service fingerprinting

Colored CLI interface

Windows & Linux support

CLI‑only (no GUI)

Requirements

Python 3.9+

Nmap (external dependency – not included)

Python packages:

python-nmap

colorama

Installation
git clone https://github.com/USERNAME/RZ-NetGuard.git
cd RZ-NetGuard
pip install python-nmap colorama

Install Nmap (Required)

Windows: https://nmap.org/download.html

Linux:

sudo apt install nmap


Verify installation:

nmap --version

Usage
python netguard.py


Menu options:

[1] Auto Network Scan
[2] Manual Smart Scan
[3] Show Status
[0] Exit

Important Notice

Nmap is NOT included in this repository

RZ‑NetGuard executes locally installed Nmap only

Scanning networks without permission is illegal

Legal Disclaimer

This project is provided for educational and defensive security purposes only.
The author is not responsible for misuse or unauthorized scanning.