# ⚡ CNMAP Pro v2.6 - Advanced Network Reconnaissance & Scanning Suite

CNMAP Pro is a modern, high-performance Graphical User Interface (GUI) wrapper for **Nmap**, built using Python and Tkinter. Designed for fast network discovery, port scanning, service version detection, and security audit workflows.

> **Original Author:** Nepalese-Noob  
> **Repository:** [https://github.com/Rup22784esh/CNMAP](https://github.com/Rup22784esh/CNMAP)

---

## ✨ Features

- ⚡ **Auto Comprehensive Scan (`-A -sV --script default`):** One-click full recon, service version detection, and default script enumeration.
- 💻 **Real-Time Streaming Terminal:** Asynchronous multi-threaded engine streams output live without freezing the GUI.
- 🎨 **Modern Cyber Dark UI:** Clean dark slate aesthetic with color-coded log output (Open ports, Filtered ports, Errors, Commands).
- 🛠️ **20+ Scan Presets:** Presets for Quick Scan (`-F`), SYN Stealth (`-sS`), UDP (`-sU`), Ping Sweep (`-sn`), Port Range (`-p`), HTTP Enumeration (`--script http-enum`), Vulnerability Audit (`--script vuln`), Heartbleed SSL, and MAC Spoofing.
- 📄 **Export Options:** Easily copy logs to clipboard or export to `.txt`, `.xml`, or `.log` report files.
- ⏱️ **Live Timer & Status Bar:** Real-time scan timer and status tracking.

---

## 🚀 Installation & Usage

### 1. Prerequisites
Ensure Python 3, Nmap, and Tkinter/Pillow libraries are installed on your Linux system:

```bash
sudo apt update
sudo apt install -y python3 python3-tk python3-pil python3-pil.imagetk nmap git
```

### 2. Clone the Repository
```bash
git clone https://github.com/Rup22784esh/CNMAP.git
cd CNMAP
```

### 3. Run the Application
```bash
python3 cnmap.py
```

---

## 📖 Quick Cheat Sheet & Presets

| Scan Preset | Nmap Arguments | Description |
| :--- | :--- | :--- |
| **Auto Comprehensive Recon** | `-A -sV --script default` | Complete OS detection, versioning, and default scripts |
| **Quick Scan** | `-F` | Fast scan of top 100 common ports |
| **Service Version Detection**| `-sV` | Identifies exact software versions running on open ports |
| **SYN Stealth Scan** | `-sS` | Stealthy half-open scan (Requires root/sudo) |
| **HTTP Enumeration** | `-sV --script http-enum` | Discovers HTTP directories and web server structure |
| **Vulnerability Audit** | `--script vuln` | Checks open ports against known CVE vulnerability scripts |

---

## 🛡️ License & Disclaimer

This tool is intended strictly for authorized security auditing, educational purposes, and legal network administration. Users are solely responsible for compliance with all applicable laws.
