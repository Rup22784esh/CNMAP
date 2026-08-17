#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===================================================================
⚡ CNMAP Pro v2.6 - Advanced Network Reconnaissance Suite
-------------------------------------------------------------------
Original Author: Nepalese-Noob
Enhanced & Redesigned with AI Assistance
===================================================================
"""

import os
import sys
import time
import shutil
import threading
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from PIL import Image, ImageTk

# --- Dark Theme Palette ---
DARK_BG      = "#0f172a"  # Deep slate background
PANEL_BG     = "#1e293b"  # Card background
PANEL_CARD   = "#334155"  # Dark accent container
BORDER_COLOR = "#475569"  # Card borders
TEXT_MAIN    = "#f8fafc"  # Primary white text
TEXT_MUTED   = "#94a3b8"  # Slate text

ACCENT_CYAN   = "#0ea5e9" # Primary Cyan
ACCENT_GREEN  = "#10b981" # Emerald Green
ACCENT_PURPLE = "#8b5cf6" # Violet Accent
ACCENT_RED    = "#ef4444" # Danger Red
ACCENT_AMBER  = "#f59e0b" # Warning Amber

CONSOLE_BG    = "#020617" # Slate 950 Terminal
CONSOLE_FG    = "#38bdf8" # Cyber Sky Terminal Text

class CNMAPApp:
    def __init__(self, root):
        self.root = root
        self.root.title("⚡ CNMAP Pro v2.6 - Advanced Network Reconnaissance Suite")
        self.root.geometry("1180x780")
        self.root.minsize(920, 620)
        self.root.configure(bg=DARK_BG)

        self.current_process = None
        self.scan_start_time = None
        self.is_scanning = False

        self._setup_styles()
        self._build_header()
        self._build_main_layout()
        self._build_statusbar()

        self._check_nmap_installation()

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use('default')

        style.configure('TFrame', background=DARK_BG)
        style.configure('Panel.TFrame', background=PANEL_BG, relief='flat')
        style.configure('Card.TFrame', background=PANEL_CARD, relief='flat')

        style.configure('TLabel', background=DARK_BG, foreground=TEXT_MAIN, font=('Segoe UI', 10))
        style.configure('Header.TLabel', background=DARK_BG, foreground=ACCENT_CYAN, font=('Segoe UI', 18, 'bold'))
        style.configure('SubHeader.TLabel', background=DARK_BG, foreground=TEXT_MUTED, font=('Segoe UI', 9))

        style.configure('TEntry', fieldbackground=CONSOLE_BG, foreground=TEXT_MAIN, insertcolor=TEXT_MAIN, borderwidth=1)
        style.configure('TCombobox', fieldbackground=CONSOLE_BG, background=PANEL_CARD, foreground=TEXT_MAIN)

    def _build_header(self):
        header_frame = tk.Frame(self.root, bg=DARK_BG, pady=10, padx=15)
        header_frame.pack(fill='x')

        title_box = tk.Frame(header_frame, bg=DARK_BG)
        title_box.pack(side='left')

        lbl_title = tk.Label(title_box, text="⚡ CNMAP Pro v2.6", font=('Segoe UI', 20, 'bold'), bg=DARK_BG, fg=ACCENT_CYAN)
        lbl_title.pack(anchor='w')

        lbl_sub = tk.Label(title_box, text="Advanced Network Reconnaissance & Port Scanner | Created by Nepalese-Noob", font=('Segoe UI', 9, 'italic'), bg=DARK_BG, fg=TEXT_MUTED)
        lbl_sub.pack(anchor='w')

        btn_box = tk.Frame(header_frame, bg=DARK_BG)
        btn_box.pack(side='right', pady=5)

        btn_guide = tk.Button(btn_box, text="📖 Scan Guide", font=('Segoe UI', 9, 'bold'), bg=PANEL_BG, fg=ACCENT_CYAN, activebackground=PANEL_CARD, activeforeground=TEXT_MAIN, bd=1, relief='solid', padx=10, pady=4, cursor='hand2', command=self.show_guide)
        btn_guide.pack(side='left', padx=4)

        btn_about = tk.Button(btn_box, text="ℹ️ About", font=('Segoe UI', 9, 'bold'), bg=PANEL_BG, fg=ACCENT_PURPLE, activebackground=PANEL_CARD, activeforeground=TEXT_MAIN, bd=1, relief='solid', padx=10, pady=4, cursor='hand2', command=self.show_about)
        btn_about.pack(side='left', padx=4)

    def _build_main_layout(self):
        main_container = tk.Frame(self.root, bg=DARK_BG, padx=15, pady=5)
        main_container.pack(fill='both', expand=True)

        # Left Controls Panel
        left_panel = tk.Frame(main_container, bg=PANEL_BG, bd=1, relief='solid', highlightbackground=BORDER_COLOR, highlightthickness=1, padx=14, pady=14, width=390)
        left_panel.pack(side='left', fill='y', padx=(0, 10))
        left_panel.pack_propagate(False)

        # --- Display plane.jpg Logo Image if exists ---
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plane.jpg')
        if os.path.exists(logo_path):
            try:
                img = Image.open(logo_path)
                img_resized = img.resize((180, 85))
                self.photo_logo = ImageTk.PhotoImage(img_resized)
                lbl_logo = tk.Label(left_panel, image=self.photo_logo, bg=PANEL_BG)
                lbl_logo.pack(anchor='center', pady=(0, 10))
            except Exception:
                pass

        tk.Label(left_panel, text="🎯 TARGET CONFIGURATION", font=('Segoe UI', 10, 'bold'), bg=PANEL_BG, fg=ACCENT_CYAN).pack(anchor='w', pady=(0, 8))

        tk.Label(left_panel, text="Target IP / Hostname / Subnet:", font=('Segoe UI', 9), bg=PANEL_BG, fg=TEXT_MAIN).pack(anchor='w')
        self.var_target = tk.StringVar(value="127.0.0.1")
        ent_target = tk.Entry(left_panel, textvariable=self.var_target, font=('Consolas', 10), bg=CONSOLE_BG, fg=TEXT_MAIN, insertbackground=TEXT_MAIN, bd=1, relief='solid')
        ent_target.pack(fill='x', pady=(2, 10))

        tk.Label(left_panel, text="Port / Port Range (e.g. 80,443 or 1-1000):", font=('Segoe UI', 9), bg=PANEL_BG, fg=TEXT_MAIN).pack(anchor='w')
        self.var_ports = tk.StringVar(value="80,443,8080,22,21,3306,5432")
        ent_ports = tk.Entry(left_panel, textvariable=self.var_ports, font=('Consolas', 10), bg=CONSOLE_BG, fg=TEXT_MAIN, insertbackground=TEXT_MAIN, bd=1, relief='solid')
        ent_ports.pack(fill='x', pady=(2, 10))

        tk.Frame(left_panel, bg=BORDER_COLOR, height=1).pack(fill='x', pady=8)

        tk.Label(left_panel, text="🛠️ SCAN PRESETS & PROFILES", font=('Segoe UI', 10, 'bold'), bg=PANEL_BG, fg=ACCENT_CYAN).pack(anchor='w', pady=(0, 8))

        self.scan_presets = {
            "⚡ Auto Comprehensive Recon (-A -sV --script default)": "-A -sV --script default",
            "🚀 Quick Scan (-F)": "-F",
            "🔍 Default Host Scan": "",
            "🛡️ Service Version Detection (-sV)": "-sV",
            "⚡ Aggressive Recon Scan (-A)": "-A",
            "🔑 SYN Stealth Scan (-sS - root)": "-sS",
            "🔌 TCP Connect Scan (-sT)": "-sT",
            "📡 UDP Scan (-sU - root)": "-sU",
            "🌐 Ping Sweep / Discovery (-sn)": "-sn",
            "🎯 Custom Port Range Scanner (-p)": "-p {ports}",
            "🕵️ Probe Scan (-Pn)": "-Pn",
            "📊 Default Probe Scan (-PB)": "-PB",
            "📋 Portlist Scanner (-PS)": "-PS",
            "📡 ICMP Scan (-PE)": "-PE",
            "🔄 Reverse IP Scan (-n)": "-n",
            "🌐 IPv6 Scan (-6)": "-6",
            "🌐 HTTP Service Enumeration (--script http-enum)": "-sV --script http-enum",
            "🔒 Vulnerability Audit Scan (--script vuln)": "--script vuln",
            "🩸 Heartbleed SSL Inspector": "-p 443 --script ssl-heartbleed",
            "🎭 Custom MAC Spoofing (--spoof-mac)": "--spoof-mac {mac}",
            "🧪 Custom Flag Command Line": "CUSTOM"
        }

        self.var_preset = tk.StringVar(value="⚡ Auto Comprehensive Recon (-A -sV --script default)")
        cb_preset = ttk.Combobox(left_panel, textvariable=self.var_preset, values=list(self.scan_presets.keys()), state="readonly")
        cb_preset.pack(fill='x', pady=(2, 10))
        cb_preset.bind("<<ComboboxSelected>>", self._on_preset_change)

        adv_frame = tk.Frame(left_panel, bg=PANEL_CARD, bd=1, relief='solid', padx=10, pady=10)
        adv_frame.pack(fill='x', pady=(0, 10))

        tk.Label(adv_frame, text="Timing Speed:", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=TEXT_MUTED).grid(row=0, column=0, sticky='w')
        self.var_timing = tk.StringVar(value="-T4")
        cb_timing = ttk.Combobox(adv_frame, textvariable=self.var_timing, values=["-T0 (Paranoid)", "-T1 (Sneaky)", "-T2 (Polite)", "-T3 (Normal)", "-T4 (Aggressive)", "-T5 (Insane)"], width=17, state="readonly")
        cb_timing.grid(row=0, column=1, sticky='e', pady=3)

        tk.Label(adv_frame, text="Verbosity:", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=TEXT_MUTED).grid(row=1, column=0, sticky='w')
        self.var_verbosity = tk.StringVar(value="-v")
        cb_verb = ttk.Combobox(adv_frame, textvariable=self.var_verbosity, values=["None", "-v (Verbose)", "-vv (Very Verbose)", "-vvv (Debug)"], width=17, state="readonly")
        cb_verb.grid(row=1, column=1, sticky='e', pady=3)

        tk.Label(adv_frame, text="Spoof MAC:", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=TEXT_MUTED).grid(row=2, column=0, sticky='w')
        self.var_mac = tk.StringVar(value="0")
        ent_mac = tk.Entry(adv_frame, textvariable=self.var_mac, font=('Consolas', 9), bg=CONSOLE_BG, fg=TEXT_MAIN, width=19, bd=1, relief='solid')
        ent_mac.grid(row=2, column=1, sticky='e', pady=3)

        # Output Format Option (Text / XML)
        tk.Label(adv_frame, text="Save Format:", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=TEXT_MUTED).grid(row=3, column=0, sticky='w')
        self.var_outformat = tk.StringVar(value="Standard Text (-oN)")
        cb_outformat = ttk.Combobox(adv_frame, textvariable=self.var_outformat, values=["Standard Text (-oN)", "XML Output (-oX)", "All Formats (-oA)"], width=17, state="readonly")
        cb_outformat.grid(row=3, column=1, sticky='e', pady=3)

        tk.Label(left_panel, text="Custom Extra Flags / Options:", font=('Segoe UI', 9), bg=PANEL_BG, fg=TEXT_MAIN).pack(anchor='w')
        self.var_custom = tk.StringVar(value="")
        ent_custom = tk.Entry(left_panel, textvariable=self.var_custom, font=('Consolas', 9), bg=CONSOLE_BG, fg=TEXT_MAIN, insertbackground=TEXT_MAIN, bd=1, relief='solid')
        ent_custom.pack(fill='x', pady=(2, 12))

        tk.Frame(left_panel, bg=PANEL_BG).pack(fill='both', expand=True)

        self.btn_run = tk.Button(left_panel, text="🚀 START AUTO SCAN", font=('Segoe UI', 11, 'bold'), bg=ACCENT_GREEN, fg='#ffffff', activebackground='#059669', activeforeground='#ffffff', bd=0, pady=10, cursor='hand2', command=self.start_scan)
        self.btn_run.pack(fill='x', pady=(0, 6))

        self.btn_stop = tk.Button(left_panel, text="⏹ STOP SCAN", font=('Segoe UI', 10, 'bold'), bg=ACCENT_RED, fg='#ffffff', activebackground='#dc2626', activeforeground='#ffffff', bd=0, pady=7, cursor='hand2', state='disabled', command=self.stop_scan)
        self.btn_stop.pack(fill='x')


        # Right Output Terminal Panel
        right_panel = tk.Frame(main_container, bg=PANEL_BG, bd=1, relief='solid', highlightbackground=BORDER_COLOR, highlightthickness=1, padx=14, pady=14)
        right_panel.pack(side='right', fill='both', expand=True)

        out_header = tk.Frame(right_panel, bg=PANEL_BG)
        out_header.pack(fill='x', pady=(0, 8))

        tk.Label(out_header, text="💻 TERMINAL OUTPUT / DISCOVERY RESULTS", font=('Segoe UI', 10, 'bold'), bg=PANEL_BG, fg=ACCENT_CYAN).pack(side='left')

        out_btn_box = tk.Frame(out_header, bg=PANEL_BG)
        out_btn_box.pack(side='right')

        btn_copy = tk.Button(out_btn_box, text="📋 Copy", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=TEXT_MAIN, activebackground=BORDER_COLOR, activeforeground=TEXT_MAIN, bd=1, relief='solid', padx=8, cursor='hand2', command=self.copy_output)
        btn_copy.pack(side='left', padx=3)

        btn_save = tk.Button(out_btn_box, text="💾 Export Log", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=ACCENT_GREEN, activebackground=BORDER_COLOR, activeforeground=TEXT_MAIN, bd=1, relief='solid', padx=8, cursor='hand2', command=self.save_output)
        btn_save.pack(side='left', padx=3)

        btn_clear = tk.Button(out_btn_box, text="🧹 Clear", font=('Segoe UI', 8, 'bold'), bg=PANEL_CARD, fg=ACCENT_AMBER, activebackground=BORDER_COLOR, activeforeground=TEXT_MAIN, bd=1, relief='solid', padx=8, cursor='hand2', command=self.clear_output)
        btn_clear.pack(side='left', padx=3)

        self.txt_output = scrolledtext.ScrolledText(right_panel, bg=CONSOLE_BG, fg=CONSOLE_FG, insertbackground=TEXT_MAIN, font=('Consolas', 10), bd=1, relief='solid', wrap='word')
        self.txt_output.pack(fill='both', expand=True)

        self.txt_output.tag_config("CMD", foreground=ACCENT_PURPLE, font=('Consolas', 10, 'bold'))
        self.txt_output.tag_config("SUCCESS", foreground=ACCENT_GREEN, font=('Consolas', 10, 'bold'))
        self.txt_output.tag_config("WARNING", foreground=ACCENT_AMBER, font=('Consolas', 10))
        self.txt_output.tag_config("ERROR", foreground=ACCENT_RED, font=('Consolas', 10, 'bold'))
        self.txt_output.tag_config("HIGHLIGHT", foreground=ACCENT_CYAN, font=('Consolas', 10, 'bold'))

        self.append_output("⚡ Welcome to CNMAP Pro v2.6!\n", "HIGHLIGHT")
        self.append_output("Select target IP/Host and press 'START AUTO SCAN' for automatic comprehensive discovery.\n", "WARNING")
        self.append_output("Results will stream live and automatically format below in real-time.\n\n", "WARNING")

    def _build_statusbar(self):
        status_frame = tk.Frame(self.root, bg=PANEL_BG, bd=1, relief='solid', padx=12, pady=5)
        status_frame.pack(fill='x', side='bottom')

        self.lbl_status = tk.Label(status_frame, text="Status: Ready", font=('Segoe UI', 9, 'bold'), bg=PANEL_BG, fg=ACCENT_GREEN)
        self.lbl_status.pack(side='left')

        self.lbl_timer = tk.Label(status_frame, text="Elapsed: 00:00", font=('Segoe UI', 9), bg=PANEL_BG, fg=TEXT_MUTED)
        self.lbl_timer.pack(side='right')

    def _check_nmap_installation(self):
        if not shutil.which("nmap"):
            self.append_output("⚠️ WARNING: 'nmap' binary was not found on this system.\n", "ERROR")
            self.append_output("Please run 'sudo apt install nmap' in terminal to install.\n\n", "WARNING")
            self.lbl_status.config(text="Status: Nmap missing", fg=ACCENT_RED)

    def _on_preset_change(self, event=None):
        preset = self.var_preset.get()
        if "MAC Spoofing" in preset:
            messagebox.showinfo("MAC Spoofing", "Specified custom MAC address in the 'Spoof MAC' field (0 for random MAC).")
        elif "Custom Flag" in preset:
            messagebox.showinfo("Custom Mode", "Type your custom nmap parameters into the 'Custom Extra Flags' field.")

    def append_output(self, text, tag=None):
        self.txt_output.insert(tk.END, text, tag)
        self.txt_output.see(tk.END)

    def clear_output(self):
        self.txt_output.delete("1.0", tk.END)

    def copy_output(self):
        content = self.txt_output.get("1.0", tk.END)
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        messagebox.showinfo("Copied", "Terminal output copied to clipboard!")

    def save_output(self):
        content = self.txt_output.get("1.0", tk.END)
        if not content.strip():
            messagebox.showwarning("Empty", "Terminal output is empty.")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt"), ("XML Files", "*.xml"), ("Log Files", "*.log"), ("All Files", "*.*")])
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)
                messagebox.showinfo("Saved", f"Log saved successfully to:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")

    def build_nmap_command(self):
        target = self.var_target.get().strip()
        if not target:
            messagebox.showerror("Input Error", "Please enter a target IP address or hostname.")
            return None

        ports = self.var_ports.get().strip()
        timing = self.var_timing.get().split()[0]
        verbosity = self.var_verbosity.get().split()[0]
        if verbosity == "None": verbosity = ""

        preset_key = self.var_preset.get()
        preset_args = self.scan_presets.get(preset_key, "")

        cmd = ["nmap"]

        if preset_args == "CUSTOM":
            custom_flags = self.var_custom.get().strip()
            if custom_flags:
                cmd.extend(custom_flags.split())
        elif "{ports}" in preset_args:
            if ports:
                cmd.extend(["-p", ports])
        elif "{mac}" in preset_args:
            mac_val = self.var_mac.get().strip() or "0"
            cmd.extend(["--spoof-mac", mac_val])
        elif preset_args:
            cmd.extend(preset_args.split())

        if timing and timing not in cmd:
            cmd.append(timing)
        if verbosity and verbosity not in cmd:
            cmd.append(verbosity)

        custom_extra = self.var_custom.get().strip()
        if custom_extra and preset_args != "CUSTOM":
            cmd.extend(custom_extra.split())

        cmd.append(target)
        return cmd

    def start_scan(self):
        if self.is_scanning:
            return

        cmd = self.build_nmap_command()
        if not cmd:
            return

        self.is_scanning = True
        self.btn_run.config(state='disabled', bg=PANEL_CARD)
        self.btn_stop.config(state='normal', bg=ACCENT_RED)
        self.lbl_status.config(text=f"Status: Scanning {self.var_target.get()}...", fg=ACCENT_AMBER)
        self.scan_start_time = time.time()

        cmd_str = " ".join(cmd)
        self.append_output(f"\n[+] Executing Auto Scan Command: {cmd_str}\n", "CMD")
        self.append_output("--------------------------------------------------\n", "CMD")

        self.scan_thread = threading.Thread(target=self._run_scan_thread, args=(cmd,), daemon=True)
        self.scan_thread.start()

        self.timer_thread = threading.Thread(target=self._update_timer, daemon=True)
        self.timer_thread.start()

    def _run_scan_thread(self, cmd):
        try:
            self.current_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1
            )

            for line in iter(self.current_process.stdout.readline, ''):
                if not line:
                    break
                tag = None
                if "open" in line.lower():
                    tag = "SUCCESS"
                elif "closed" in line.lower() or "filtered" in line.lower():
                    tag = "WARNING"
                elif "error" in line.lower() or "failed" in line.lower():
                    tag = "ERROR"
                elif "nmap scan report" in line.lower():
                    tag = "HIGHLIGHT"

                self.root.after(0, self.append_output, line, tag)

            self.current_process.stdout.close()
            self.current_process.wait()

            return_code = self.current_process.returncode
            if return_code == 0:
                self.root.after(0, self.append_output, "\n[✔] Auto Comprehensive Scan Completed Successfully!\n", "SUCCESS")
                self.root.after(0, self.lbl_status.config, {"text": "Status: Scan Finished", "fg": ACCENT_GREEN})
            else:
                self.root.after(0, self.append_output, f"\n[!] Scan terminated or exited with code {return_code}\n", "WARNING")
                self.root.after(0, self.lbl_status.config, {"text": "Status: Idle", "fg": TEXT_MUTED})

        except Exception as e:
            self.root.after(0, self.append_output, f"\n[❌] Execution Error: {e}\n", "ERROR")
            self.root.after(0, self.lbl_status.config, {"text": "Status: Error", "fg": ACCENT_RED})

        finally:
            self.is_scanning = False
            self.current_process = None
            self.root.after(0, self.btn_run.config, {"state": "normal", "bg": ACCENT_GREEN})
            self.root.after(0, self.btn_stop.config, {"state": "disabled", "bg": PANEL_CARD})

    def _update_timer(self):
        while self.is_scanning:
            if self.scan_start_time:
                elapsed = int(time.time() - self.scan_start_time)
                mins, secs = divmod(elapsed, 60)
                time_str = f"Elapsed: {mins:02d}:{secs:02d}"
                self.root.after(0, self.lbl_timer.config, {"text": time_str})
            time.sleep(1)

    def stop_scan(self):
        if self.current_process and self.is_scanning:
            try:
                self.current_process.terminate()
                self.append_output("\n[!] Stopping scan process requested by user...\n", "ERROR")
            except Exception as e:
                self.append_output(f"\n[!] Error stopping process: {e}\n", "ERROR")

    def show_guide(self):
        guide_win = tk.Toplevel(self.root)
        guide_win.title("📖 Network Scanning Guide & Cheatsheet")
        guide_win.geometry("700x540")
        guide_win.configure(bg=DARK_BG)

        txt = scrolledtext.ScrolledText(guide_win, bg=CONSOLE_BG, fg=TEXT_MAIN, font=('Consolas', 10), padx=12, pady=12)
        txt.pack(fill='both', expand=True)

        guide_content = """
=====================================================
⚡ CNMAP PRO v2.6 - NETWORK SCANNING CHEATSHEET
=====================================================

1. BASIC SCAN TYPES:
   • Default Scan: nmap <target>
     Scans top 1,000 common TCP ports.
   • Quick Scan (-F): nmap -F <target>
     Fast scan of top 100 ports.
   • Port Range (-p): nmap -p 1-65535 <target>
     Scans specified custom ports.

2. HOST DISCOVERY & RECON:
   • Ping Sweep (-sn): nmap -sn 192.168.1.0/24
     Discovers live hosts without port scanning.
   • No Ping (-Pn): nmap -Pn <target>
     Treats all hosts as online (bypasses ICMP block).

3. SERVICE & OS DETECTION:
   • Service Version (-sV): nmap -sV <target>
     Detects software names and exact versions on open ports.
   • Aggressive Scan (-A): nmap -A <target>
     Enables OS detection, version detection, script scanning, and traceroute.

4. ADVANCED TECHNIQUES:
   • SYN Stealth Scan (-sS): nmap -sS <target> (Requires Root/Sudo)
     Half-open stealth scan.
   • MAC Spoofing (--spoof-mac): nmap --spoof-mac 0 <target>
     Spoofs MAC address to test filter rules.
   • Vulnerability Audit: nmap --script vuln <target>
     Checks target for known CVE vulnerabilities.
   • HTTP Enumeration: nmap -sV --script http-enum <target>
     Discovers HTTP directories and web services.

5. TIMING OPTIMIZATION:
   • -T0 (Paranoid) / -T1 (Sneaky): Slow for IDS evasion.
   • -T4 (Aggressive): Recommended for fast reliable networks.
   • -T5 (Insane): Extremely aggressive, may drop packets on poor links.
"""
        txt.insert(tk.END, guide_content)
        txt.config(state='disabled')

    def show_about(self):
        about_text = """⚡ CNMAP Pro v2.6
-----------------------------------------
Original Developer: Nepalese-Noob
GUI & Backend Redesign: Advanced AI Pair Programming

CNMAP is a powerful graphical interface for Nmap, designed to perform quick, reliable network discovery, port scanning, and service reconnaissance.

Features:
• Real-time streaming output terminal window
• Non-blocking multi-threaded scanning architecture
• Presets for host discovery, port range, OS detection & NSE scripts
• Output export to text/log file
• MAC Spoofing & Custom Command Line Support
"""
        messagebox.showinfo("About CNMAP Pro", about_text)

def main():
    root = tk.Tk()
    app = CNMAPApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
