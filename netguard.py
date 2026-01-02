import socket
import ipaddress
import datetime
import nmap
from colorama import Fore, Style, init

init(autoreset=True)

BLUE = Fore.BLUE
RED = Fore.RED
GREEN = Fore.GREEN
YELLOW = Fore.YELLOW
RESET = Style.RESET_ALL


# ================= BANNER =================
def banner():
    print(BLUE + r"""
██████╗ ███████╗      ███╗   ██╗███████╗████████╗ ██████╗  █████╗ ██████╗ ██████╗ 
██╔══██╗╚══███╔╝      ████╗  ██║██╔════╝╚══██╔══╝██╔════╝ ██╔══██╗██╔══██╗██╔══██╗
██████╔╝  ███╔╝ █████╗██╔██╗ ██║█████╗     ██║   ██║  ███╗███████║██████╔╝██║  ██║
██╔══██╗ ███╔╝  ╚════╝██║╚██╗██║██╔══╝     ██║   ██║   ██║██╔══██║██╔══██╗██║  ██║
██║  ██║███████╗      ██║ ╚████║███████╗   ██║   ╚██████╔╝██║  ██║██║  ██║██████╔╝
╚═╝  ╚═╝╚══════╝      ╚═╝  ╚═══╝╚══════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝
""" + RESET)
    print(GREEN + "RZ‑NetGuard v1.6")
    print("Defensive Network Security Tool")
    print("Author: Rzaeen\n")


# ================= CORE =================
class NetGuard:

    def __init__(self):
        self.nm = nmap.PortScanner()
        self.devices = []

    def log(self, msg, color=GREEN):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(color + f"[{now}] {msg}" + RESET)

    # ================= DEVICE CLASS =================
    def classify_device(self, ip):
        if ip.endswith(".1"):
            return "Router"
        return "PC / Device"

    # ================= AUTO SCAN (FIXED) =================
    def auto_scan(self):
        self.devices.clear()

        local_ip = socket.gethostbyname(socket.gethostname())
        network = ipaddress.ip_network(local_ip + "/24", strict=False)

        self.log(f"Local IP: {local_ip}", YELLOW)
        self.log(f"Network: {network}", YELLOW)
        self.log("Auto Scan: Discovery + Open Ports", YELLOW)

        # STEP 1: DISCOVERY
        self.nm.scan(hosts=str(network), arguments="-sn")

        for host in self.nm.all_hosts():
            if self.nm[host].state() == "up":
                device_type = self.classify_device(host)
                self.log(f"Device Found: {host} | {device_type}", BLUE)

                # STEP 2: LIGHT PORT SCAN
                self.nm.scan(host, arguments="--top-ports 50 -T4")

                open_ports = []

                if 'tcp' in self.nm[host]:
                    for port, data in self.nm[host]['tcp'].items():
                        if data['state'] == 'open':
                            open_ports.append(port)
                            print(f"   🔓 {port}/tcp → {data['name']}")

                if not open_ports:
                    print("   No open ports detected")

                self.devices.append({
                    "ip": host,
                    "type": device_type,
                    "ports": open_ports
                })

                print(RED + "-" * 45 + RESET)

        self.log(f"Real devices found: {len(self.devices)}", GREEN)

    # ================= SMART MANUAL SCAN =================
    def smart_nmap(self, target):
        self.log(f"Smart Step‑By‑Step Scan on {target}", RED)

        steps = [
            ("Ping Scan", "-sn"),
            ("Fast Scan", "-F"),
            ("TCP SYN Scan", "-sS"),
            ("OS Detection", "-O"),
            ("Service Detection", "-sV"),
            ("Vulnerability Scan", "--script vuln")
        ]

        step = 1

        for name, args in steps:
            self.log(f"[STEP {step}] {name}", YELLOW)
            self.nm.scan(target, arguments=args)

            for host in self.nm.all_hosts():
                self.log(f"Host: {host}", BLUE)

                if 'tcp' in self.nm[host]:
                    for port, data in self.nm[host]['tcp'].items():
                        if data['state'] == 'open':
                            print(f"  {port}/tcp → {data['name']}")

                if 'osmatch' in self.nm[host] and self.nm[host]['osmatch']:
                    print(f"  OS: {self.nm[host]['osmatch'][0]['name']}")

                if 'hostscript' in self.nm[host]:
                    for s in self.nm[host]['hostscript']:
                        print(f"  {s['id']}")

            print(RED + "-" * 50 + RESET)
            step += 1

        self.log("Scan Completed Successfully", GREEN)

    # ================= STATUS =================
    def status(self):
        print(BLUE + f"Devices stored: {len(self.devices)}" + RESET)
        for d in self.devices:
            ports = ",".join(map(str, d["ports"])) if d["ports"] else "None"
            print(f"{d['ip']} | {d['type']} | Ports: {ports}")

    # ================= MENU =================
    def menu(self):
        while True:
            print(RED + """
[1] Auto Network Scan (Devices + Ports)
[2] Manual IP / Network Scan (Advanced Nmap)
[3] Show Status
[0] Exit
""" + RESET)

            choice = input("Select option: ").strip()

            if choice == "1":
                self.auto_scan()
            elif choice == "2":
                target = input("Enter target IP or CIDR: ").strip()
                self.smart_nmap(target)
            elif choice == "3":
                self.status()
            elif choice == "0":
                break
            else:
                print("Invalid option")


# ================= RUN =================
if __name__ == "__main__":
    banner()
    NetGuard().menu()
