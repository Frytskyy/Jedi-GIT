#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔═══════════════════════════════════════════════════════════════╗
║           🌌 JEDI GIT MASTER 🌌                              ║
║                                                               ║
║   A long time ago in a VPN far, far away...                   ║
║   Git repositories needed protection from the dark side       ║
║                                                               ║
║   May the Source be with you!                                 ║
╚═══════════════════════════════════════════════════════════════╝

Jedi Git Master - VPN Git Server Management Suite
==================================================

A comprehensive Jedi utility for deploying and managing self-hosted Git servers 
in VPN networks. This tool uses Star Wars humor and references because managing 
enterprise Git infrastructure should be fun, not just another boring deployment 
script. The Source is strong with this one!

Look, after spending countless nights debugging Git hooks and fighting with 
Docker networks, I figured... why not make it enjoyable? Besides, telling your 
team "The Git Force is strong today" during standup meetings is way more fun 
than "The servers are operational" :)

Created by: Volodymyr Frytskyy (WhitemanV)
Website: https://www.vladonai.com/about-resume
GitHub: https://github.com/Frytskyy/Jedi-GIT

Features:
---------
✅ Automated Gitea + PostgreSQL deployment in Docker containers
✅ Complete VPN-aware Git server installation and configuration
✅ Real-time security monitoring with activity tracking
✅ Multi-channel notifications (Email, Telegram, local logs)
✅ Automated backup system with retention policies
✅ Encryption for sensitive credentials (because Sith Lords are everywhere)
✅ Repository statistics and disk usage monitoring
✅ Interactive CLI with colorful, user-friendly interface
✅ Daemon mode for continuous monitoring
✅ Comprehensive logging system with rotation
✅ One-command installation and uninstallation
✅ Service control (start/stop/restart) with status monitoring

Star Wars Humor Notice:
----------------------
This application uses Star Wars references, Jedi/Sith terminology, and galactic 
metaphors throughout the interface. This is purely for entertainment value and 
to make DevOps work more engaging. No actual Force powers are required to 
operate this software (though they'd certainly help during critical incidents)!

Why Star Wars? Because configuring Git servers at 3 AM while battling Docker 
networking issues feels like fighting the Empire... might as well have some fun 
with it. Plus, "The Source will be with you, always" sounds infinitely cooler 
than "Your Git repositories are properly configured" :)

Use Cases:
----------
- Deploy private Git server in your VPN for secure team collaboration
- Monitor Git activity across your network (because trust, but verify)
- Get instant alerts when someone pushes code at 2 AM (we've all been there)
- Manage backups without thinking about it (unlike your user's commit messages)
- Run multiple Git instances for different projects or clients
- Keep your source code safe from the dark side (aka public internet)

License:
--------
MIT License with Attribution Requirement

Copyright (c) 2025 Volodymyr Frytskyy (WhitemanV) (https://www.vladonai.com/about-resume)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

Attribution Requirement: Any use of this software, whether modified or unmodified,
must include attribution to the original author and a link to 
https://www.vladonai.com/about-resume

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Installation & Dependencies:
----------------------------
1. Install Python 3.6 or newer (if you're still on 2.7... seriously, what year is it?)
   
2. Install Docker and Docker Compose:
   # Ubuntu/Debian (the civilized way):
   sudo apt update && sudo apt install docker.io docker-compose
   sudo systemctl enable docker
   sudo systemctl start docker
   
   # CentOS/RHEL (for those who enjoy pain):
   sudo yum install docker docker-compose
   sudo systemctl enable docker
   sudo systemctl start docker
   
   # Add your user to docker group (optional, but convenient):
   sudo usermod -aG docker $USER
   # Then logout and login again

3. The script auto-installs Python dependencies, but you can pre-install them:
   pip3 install colorama requests cryptography psutil docker
   
   Or if you get permission errors (we've all been there):
   pip3 install --user colorama requests cryptography psutil docker

4. Download and run the script:
   wget https://raw.githubusercontent.com/Frytskyy/Jedi-Git/main/jedi_git_master.py
   chmod +x jedi_git_master.py
   sudo ./jedi_git_master.py

5. First time? Just run the interactive menu:
   sudo ./jedi_git_master.py
   
   Then select option [1] to install and follow the Force... err, prompts.

Command Line Usage:
-------------------
# Interactive menu (recommended for Jedi Padawans):
sudo ./jedi_git_master.py

# Direct commands (for experienced Jedi Masters):
sudo ./jedi_git_master.py install          # Deploy the Git server
sudo ./jedi_git_master.py monitor          # Run security check once
sudo ./jedi_git_master.py monitor --cron   # Silent mode for cron jobs
sudo ./jedi_git_master.py backup           # Create backup now
sudo ./jedi_git_master.py status           # Show system status
sudo ./jedi_git_master.py uninstall        # Remove everything (may the Force forgive you)

Setting Up Monitoring Daemon:
------------------------------
Add to root's crontab for automatic monitoring every 5 minutes:
*/5 * * * * /usr/bin/python3 /path/to/jedi_git_master.py monitor --cron

Or for real-time notifications, run it more frequently:
*/1 * * * * /usr/bin/python3 /path/to/jedi_git_master.py monitor --cron

Configuration Notes:
--------------------
- All configs stored in: /opt/jedi_git/config/
- Data directory: /opt/jedi_git/data/
- Backups: /opt/jedi_git/backups/
- Logs: /opt/jedi_git/logs/
- Default Git server IP: 192.168.100.9 (configure in first run)
- HTTP port: 8080 (customizable)
- SSH port: 2222 (because 22 is too mainstream)

Security Features:
------------------
- All sensitive tokens encrypted with Fernet symmetric encryption
- Secret key stored in /opt/jedi_git/config/.secret.key (chmod 600)
- Monitors for suspicious activities: unauthorized logins, SSH key additions, 
  unusual push/clone patterns
- Alerts via multiple channels: local logs, email, Telegram
- Activity tracking with IP addresses and timestamps
- Failed login attempt detection (future feature - blame it on the Sith)

Troubleshooting:
----------------
Q: "Docker isn't running!"
A: sudo systemctl start docker (the Force requires activation)

Q: "Can't connect to Git server!"
A: Check firewall rules, verify VPN connection, ensure IP is correct

Q: "Notifications not working!"
A: Run option [8] Test Notifications from menu to diagnose

Q: "Backup failed - no space!"
A: The script checks free space automatically, but clean up old backups manually if needed

Q: "Help! Everything is broken!"
A: Come on! Ask your Jedi master for help...

Contributing:
-------------
Found a bug? Have an idea? Want to add more Star Wars references? 
Pull requests are welcome at: https://github.com/Frytskyy/Jedi-Git

Please include:
- Clear description of changes
- Testing details (we don't deploy to production at 5 PM on Friday... usually)
- At least one Star Wars pun (negotiable, but highly encouraged)

Known Issues / TODO:
--------------------
- Windows support: Theoretically possible via WSL, but... do you really want to?
- Multi-server deployment: Coming soon (manage multiple Git servers from one control panel)
- Advanced security alerts: ML-based anomaly detection (because why not?)
- Grafana integration: Pretty graphs make managers happy
- User management CLI: Currently via Gitea web UI only
- Backup encryption: Coming in next version... may be...
- Repository migration tools: Import from GitHub/GitLab
- Automated SSL/TLS with Let's Encrypt
- Integration with other VPN managers: WireGuard, OpenVPN, etc.

Credits & Thanks:
-----------------
- Gitea team for an excellent self-hosted Git solution
- George Lucas for creating the Star Wars universe (and giving us endless puns)
- PostgreSQL team for a database that actually works
- Docker for making deployment not completely terrible
- My team for tolerating all the Star Wars references in production logs
- Coffee, for obvious reasons

Final Words:
------------
Remember: "Do or do not. There is no try" - Master Yoda
But also: "Always commit before you pull" - Master DevOps

May the Source be with you! 🌟
"""

import sys
import os
import subprocess
import json
import shutil
import time
import re
import socket
from pathlib import Path
from datetime import datetime, timedelta

# Auto-install dependencies - gathering Force crystals
REQUIRED_PACKAGES = ['colorama', 'requests', 'cryptography', 'psutil', 'docker']

def ensureDependencies():
    print("🔍 Checking dependencies... (like scanning for midi-chlorians)")
    missingPkgs = []
    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg)
        except ImportError:
            missingPkgs.append(pkg)
    
    if missingPkgs:
        print(f"📦 Installing {len(missingPkgs)} packages: {', '.join(missingPkgs)}")
        for pkg in missingPkgs:
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--user', pkg], 
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                print(f"  ✓ {pkg} (crystal acquired)")
            except Exception as e:
                print(f"  ✗ Failed: {pkg}. The Force is weak. Try: sudo pip3 install {pkg} --break-system-packages")
                return False
    return True

if not ensureDependencies():
    sys.exit(1)

# Import after dependency check
from colorama import init, Fore, Style
import psutil
import docker
import requests
from cryptography.fernet import Fernet

init(autoreset=True)

# Constants - the ancient Jedi texts
BASE_DIR           = Path("/opt/jedi_git")
CONFIG_DIR         = BASE_DIR / "config"
DATA_DIR           = BASE_DIR / "data"
BACKUP_DIR         = BASE_DIR / "backups"
LOG_DIR            = BASE_DIR / "logs"
CONFIG_FILE        = CONFIG_DIR / "config.json"
SECRET_KEY_FILE    = CONFIG_DIR / ".secret.key"
COMPOSE_FILE       = DATA_DIR / "docker-compose.yml"
GITEA_DATA         = DATA_DIR / "gitea"
POSTGRES_DATA      = DATA_DIR / "postgres"

# Default config
DEFAULT_CONFIG = {
    "git_server": {
        "ip": "192.168.100.9",
        "http_port": 8080,
        "ssh_port": 2222,
        "hostname": "git.local",
        "admin_username": "",
        "admin_email": ""
    },
    "monitoring": {
        "enabled": True,
        "check_interval_minutes": 5,
        "alert_on_push": True,
        "alert_on_clone": True,
        "alert_on_login": True,
        "alert_on_ssh_key": True
    },
    "notifications": {
        "email": {
            "enabled": False,
            "to": "",  # will be filled from admin email automatically
            "smtp_server": "localhost",
            "smtp_port": 587,
            "smtp_username": "",
            "smtp_password_encrypted": "",
            "from": "gitmaster@localhost",
            "use_tls": True
        },
        "telegram": {
            "enabled": False,
            "bot_token_encrypted": "",
            "chat_id": ""
        },
        "local": {
            "enabled": True  # always log locally
        }
    },
    "backup": {
        "enabled": True,
        "max_backups": 3,
        "min_free_space_gb": 5,
        "retention_days": 30
    },
    "logs": {
        "retention_days": 180,
        "max_size_mb": 500
    }
}

DOCKER_COMPOSE_TEMPLATE = """version: "3"

services:
  db:
    image: postgres:15-alpine
    container_name: jedi_postgres
    restart: always
    environment:
      - POSTGRES_USER=gitea
      - POSTGRES_PASSWORD=giteapassword
      - POSTGRES_DB=gitea
    volumes:
      - ./postgres:/var/lib/postgresql/data
    networks:
      - gitea_internal

  gitea:
    image: gitea/gitea:1.21
    container_name: jedi_gitea
    restart: always
    depends_on:
      - db
    environment:
      - USER_UID=1000
      - USER_GID=1000
      - GITEA__database__DB_TYPE=postgres
      - GITEA__database__HOST=db:5432
      - GITEA__database__NAME=gitea
      - GITEA__database__USER=gitea
      - GITEA__database__PASSWD=giteapassword
      - GITEA__server__DOMAIN={ip}
      - GITEA__server__HTTP_PORT=3000
      - GITEA__server__ROOT_URL=http://{ip}:{http_port}/
      - GITEA__server__SSH_PORT={ssh_port}
      - GITEA__server__DISABLE_REGISTRATION=true
      - GITEA__security__INSTALL_LOCK=true
    volumes:
      - ./gitea:/data
      - /etc/timezone:/etc/timezone:ro
      - /etc/localtime:/etc/localtime:ro
    ports:
      - "{ip}:{http_port}:3000"
      - "{ip}:{ssh_port}:22"
    networks:
      - gitea_internal

networks:
  gitea_internal:
    driver: bridge
"""


class JediGitMaster:
    """Main controller class - Yoda would be proud"""
    
    def __init__(self):
        self.config        = None
        self.cipher        = None
        self.dockerClient  = None
        self.lastCheckFile = LOG_DIR / "last_check.json"
        
        self._ensureDirectories()
        self._initEncryption()
        self._loadConfig()
    
    def _ensureDirectories(self):
        """Create directory structure - building the Jedi Temple"""
        for directory in [BASE_DIR, CONFIG_DIR, DATA_DIR, BACKUP_DIR, LOG_DIR]:
            directory.mkdir(parents=True, exist_ok=True)
    
    def _initEncryption(self):
        """Initialize encryption - protect secrets from Sith spies"""
        if not SECRET_KEY_FILE.exists():
            key = Fernet.generate_key()
            SECRET_KEY_FILE.write_bytes(key)
            SECRET_KEY_FILE.chmod(0o600)
        
        key = SECRET_KEY_FILE.read_bytes()
        self.cipher = Fernet(key)
    
    def _loadConfig(self):
        """Load config - consulting the ancient holocron"""
        if not CONFIG_FILE.exists():
            self.config = DEFAULT_CONFIG.copy()
            self._saveConfig()
        else:
            with open(CONFIG_FILE, 'r') as f:
                self.config = json.load(f)
    
    def _saveConfig(self):
        """Save config to JSON"""
        with open(CONFIG_FILE, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def encryptToken(self, token):
        """Encrypt sensitive token"""
        return self.cipher.encrypt(token.encode()).decode()
    
    def decryptToken(self, encryptedToken):
        """Decrypt sensitive token"""
        try:
            return self.cipher.decrypt(encryptedToken.encode()).decode()
        except:
            return ""
    
    # ===== INPUT VALIDATION - Don't trust the dark side =====
    
    def _validateIP(self, ipAddress):
        """Validate IP address - check if Force signature is valid"""
        if not ipAddress:
            return False, "IP cannot be empty, young padawan"
        
        # Basic IP format check
        parts = ipAddress.split('.')
        if len(parts) != 4:
            return False, "Invalid IP format. Use X.X.X.X (like 192.168.100.10)"
        
        try:
            for part in parts:
                num = int(part)
                if num < 0 or num > 255:
                    return False, f"Invalid octet: {num}. Must be 0-255"
        except ValueError:
            return False, "IP must contain only numbers and dots"
        
        # Check VPN range
        if not ipAddress.startswith('192.168.100.'):
            print(f"{Fore.YELLOW}⚠️  Warning: IP is outside VPN range (192.168.100.x){Style.RESET_ALL}")
            confirm = input("Continue anyway? (yes/no): ").lower()
            if confirm != 'yes':
                return False, "IP must be in VPN range 192.168.100.x"
        
        # Check if IP is reachable
        try:
            socket.gethostbyname(socket.gethostname())
        except:
            pass  # Non-critical
        
        return True, "IP valid - the Force is strong with this one"
    
    def _validateHostname(self, hostname):
        """Validate hostname - supports both simple names and FQDN"""
        if not hostname:
            return False, "Hostname cannot be empty"
        
        if len(hostname) > 253:
            return False, "Hostname too long (max 253 chars)"
        
        # Regex that allows dots: git.local, git1.allmynotes.org, etc.
        # Format: label(.label)* where each label is 1-63 chars, alphanumeric + hyphens
        pattern = r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)*[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?$'
        
        if not re.match(pattern, hostname):
            return False, "Invalid hostname. Use: letters, numbers, hyphens, dots (e.g., git.local or git1.example.org)"
        
        return True, "Hostname valid - the DNS will be with you"
        
    def _validatePort(self, port, portType="port"):
        """Validate port number"""
        try:
            port = int(port)
            if port < 1024 or port > 65535:
                return False, f"{portType} must be between 1024-65535"
            return True, f"{portType} valid"
        except ValueError:
            return False, f"{portType} must be a number"
    
    def _validateChatID(self, chatId):
        """Validate Telegram chat ID"""
        if not chatId:
            return False, "Chat ID cannot be empty"
        
        if not re.match(r'^-?\d+$', chatId):
            return False, "Chat ID must be a number (can be negative)"
        
        return True, "Chat ID valid"
    
    # ===== FANCY UI HELPERS =====
    
    def _printBox(self, text, color=Fore.CYAN):
        """Print text in a fancy box"""
        lines = text.split('\n')
        maxLen = max(len(line) for line in lines)
        
        print(f"{color}╔{'═' * (maxLen + 2)}╗{Style.RESET_ALL}")
        for line in lines:
            padding = maxLen - len(line)
            print(f"{color}║{Style.RESET_ALL} {line}{' ' * padding} {color}║{Style.RESET_ALL}")
        print(f"{color}╚{'═' * (maxLen + 2)}╝{Style.RESET_ALL}")
    
    def _printProgress(self, current, total, text="Progress"):
        """Print progress bar - like lightsaber charging"""
        percent = int((current / total) * 100)
        filled = int((current / total) * 40)
        bar = '█' * filled + '░' * (40 - filled)
        
        print(f"\r{text}: {Fore.CYAN}[{bar}]{Style.RESET_ALL} {percent}%", end='', flush=True)
        if current == total:
            print()  # New line when complete
    
    def _printStep(self, stepNum, totalSteps, text):
        """Print installation step"""
        print(f"\n{Fore.YELLOW}[{stepNum}/{totalSteps}]{Style.RESET_ALL} {text}")
    
    # ===== INSTALLATION =====
    
    def install(self):
        """Install and deploy Git server - train a new Jedi Order"""
        self._printBox("🌌 JEDI GIT SERVER INSTALLATION 🌌\n\nIn the beginning, there was chaos...\nNow there will be order!", Fore.CYAN)
        
        # Check if already installed
        if COMPOSE_FILE.exists():
            print(f"\n{Fore.YELLOW}⚠️  Installation detected. The Force is already present here.{Style.RESET_ALL}")
            reinstall = input("Reinstall? This will preserve data but regenerate configs (yes/no): ").lower()
            if reinstall != 'yes':
                return False
        
        # Check Docker
        self._printStep(1, 8, "Checking Docker installation...")
        if not self._checkDockerInstalled():
            print(f"{Fore.RED}❌ Docker not found! The prophecy cannot be fulfilled!{Style.RESET_ALL}")
            print(f"\n{Fore.CYAN}Install Docker with:{Style.RESET_ALL}")
            print(f"  curl -fsSL https://get.docker.com | sh")
            print(f"  sudo usermod -aG docker $USER")
            print(f"  # Then logout/login and try again")
            return False
        print(f"{Fore.GREEN}✓ Docker found - the Force is strong{Style.RESET_ALL}")
        
        # Get server IP
        self._printStep(2, 8, "Configuring network settings...")
        while True:
            defaultIp = self.config['git_server']['ip']
            serverIp = input(f"Enter server VPN IP [{defaultIp}]: ").strip() or defaultIp
            
            valid, message = self._validateIP(serverIp)
            if valid:
                self.config['git_server']['ip'] = serverIp
                print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")
                break
            else:
                print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
        
        # Get hostname
        while True:
            defaultHostname = self.config['git_server']['hostname']
            hostname = input(f"Enter hostname [{defaultHostname}]: ").strip() or defaultHostname
            
            valid, message = self._validateHostname(hostname)
            if valid:
                self.config['git_server']['hostname'] = hostname
                print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")
                break
            else:
                print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
        
        # Get ports
        httpPort = input(f"HTTP port [{self.config['git_server']['http_port']}]: ").strip()
        if httpPort:
            valid, message = self._validatePort(httpPort, "HTTP port")
            if valid:
                self.config['git_server']['http_port'] = int(httpPort)
            else:
                print(f"{Fore.YELLOW}⚠️  {message}. Using default.{Style.RESET_ALL}")
        
        sshPort = input(f"SSH port [{self.config['git_server']['ssh_port']}]: ").strip()
        if sshPort:
            valid, message = self._validatePort(sshPort, "SSH port")
            if valid:
                self.config['git_server']['ssh_port'] = int(sshPort)
            else:
                print(f"{Fore.YELLOW}⚠️  {message}. Using default.{Style.RESET_ALL}")
        
        self._saveConfig()
        
        # Generate docker-compose.yml
        self._printStep(3, 8, "Generating docker-compose.yml (the sacred texts)...")
        composeContent = DOCKER_COMPOSE_TEMPLATE.format(
            ip=self.config['git_server']['ip'],
            http_port=self.config['git_server']['http_port'],
            ssh_port=self.config['git_server']['ssh_port']
        )
        COMPOSE_FILE.write_text(composeContent)
        print(f"{Fore.GREEN}✓ docker-compose.yml created at {COMPOSE_FILE}{Style.RESET_ALL}")
        
        # Create data directories
        self._printStep(4, 8, "Creating data directories (building the Temple)...")
        GITEA_DATA.mkdir(parents=True, exist_ok=True)
        POSTGRES_DATA.mkdir(parents=True, exist_ok=True)
        print(f"{Fore.GREEN}✓ Temple constructed{Style.RESET_ALL}")
        
        # Configure firewall
        self._printStep(5, 8, "Configuring firewall (deflector shields)...")
        self._configureFirewall()
        
        # Pull Docker images
        self._printStep(6, 8, "Pulling Docker images (summoning the droids)...")
        print(f"This may take a few minutes on first run...")
        result = subprocess.run(['docker', 'compose', 'pull'], cwd=DATA_DIR, 
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if result.returncode == 0:
            print(f"{Fore.GREEN}✓ Images ready{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️  Pull had issues, but continuing...{Style.RESET_ALL}")
        
        # Start containers
        self._printStep(7, 8, "Starting containers (launching into hyperspace)...")
        result = subprocess.run(['docker', 'compose', 'up', '-d'], cwd=DATA_DIR, 
                                capture_output=True, text=True)
        if result.returncode == 0:
            print(f"{Fore.GREEN}✓ Containers launched{Style.RESET_ALL}")
            
            # Wait for services
            print(f"\n{Fore.CYAN}Waiting for services to initialize...{Style.RESET_ALL}")
            for i in range(1, 11):
                self._printProgress(i, 10, "Initializing")
                time.sleep(2)
            
            # Check if running
            giteaStatus = self._getContainerStatus('jedi_gitea')
            if giteaStatus == 'running':
                print(f"{Fore.GREEN}✓ Gitea is running!{Style.RESET_ALL}")
                self._printFirstTimeSetupInstructions()
            else:
                print(f"{Fore.YELLOW}⚠️  Gitea status: {giteaStatus}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}✗ Failed to start containers{Style.RESET_ALL}")
            print(result.stderr)
            return False
        
        # Setup cron
        self._printStep(8, 8, "Setting up monitoring (training a Jedi sentinel)...")
        self._setupCronJob()
        
        # Success!
        print(f"\n{Fore.GREEN}{'═' * 64}{Style.RESET_ALL}")
        self._printBox(
            "✨ INSTALLATION COMPLETE ✨\n\n"
            "The Jedi Git Order has been established!\n"
            "Your repositories are now protected by the Force.",
            Fore.GREEN
        )
        
        # Print instructions
        self._printInstructions()
        
        self.sendNotification("🎉 Jedi Git Server installed successfully! A new hope begins!", "INFO")
        return True
    
    def _printFirstTimeSetupInstructions(self):
        """Print instructions for first-time admin setup - the prophecy of the Chosen One"""
        cfg = self.config['git_server']
        
        print(f"\n{Fore.YELLOW}{'═' * 64}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{Style.BRIGHT}⚠️  CRITICAL - THE FIRST JEDI MASTER RITUAL ⚠️{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'═' * 64}{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}Gitea follows the ancient Jedi tradition:{Style.RESET_ALL}\n")
        print(f"  🔐 {Fore.GREEN}The first registered user automatically becomes the Admin!{Style.RESET_ALL}")
        print(f"     {Fore.CYAN}(Like Yoda... but hopefully less green and wrinkly){Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}What you must do NOW (before the Sith arrives):{Style.RESET_ALL}\n")
        print(f"  1. Open your browser: {Fore.CYAN}http://{cfg['ip']}:{cfg['http_port']}{Style.RESET_ALL}")
        print(f"  2. Click {Fore.GREEN}'Register'{Style.RESET_ALL} (NOT 'Sign In' - padawan mistake!)")
        print(f"  3. Create your admin account:")
        print(f"     • Username: {Fore.GREEN}admin{Style.RESET_ALL} (or your Jedi name)")
        print(f"     • Email: your@email.com")
        print(f"     • Password: (strong like Wookiee, not '12345' like luggage code!)")
        print(f"  4. {Fore.RED}DO NOT DELAY!{Style.RESET_ALL} Do it NOW before some Sith lord registers first!\n")
        
        print(f"{Fore.CYAN}Why this matters (or: How I Learned to Stop Worrying and Love the First User):{Style.RESET_ALL}")
        print(f"  • If someone else registers first - they become the admin")
        print(f"    {Fore.RED}(Imagine Jar Jar Binks as your admin... *shudders*){Style.RESET_ALL}")
        print(f"  • Registration is now locked (DISABLE_REGISTRATION=true)")
        print(f"  • Only admin can create other users")
        print(f"  • This is the Way. The only Way. There is no other Way.\n")
        
        print(f"{Fore.YELLOW}{'═' * 64}{Style.RESET_ALL}\n")
        
        # Ask the user
        choice = input(f"{Fore.GREEN}Have you claimed your destiny as the Chosen One? [Y/n]: {Style.RESET_ALL}").strip().lower()
        if choice in ['', 'y', 'yes']:
            print(f"\n{Fore.GREEN}✓ Excellent! The Force is strong with you!{Style.RESET_ALL}\n")
            
            # Ask for credentials to save in config
            username = input(f"Enter the admin username you just created: ").strip()
            email    = input(f"Enter the admin email: ").strip()
            
            if username and email:
                self.config['git_server']['admin_username'] = username
                self.config['git_server']['admin_email']    = email
                if not self.config['notifications']['email']['to']:
                    self.config['notifications']['email']['to'] = email
                self._saveConfig()
                print(f"{Fore.GREEN}✓ Credentials saved to config (holocron updated){Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}⚠️  STOP EVERYTHING! Create your admin account NOW!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Remember: 'Do or do not. There is no try.' - Master Yoda{Style.RESET_ALL}")
            print(f"Press Enter when you have completed your Jedi training...")
            input()       
             
    def _printInstructions(self):
        """Print post-installation instructions"""
        cfg = self.config['git_server']
        
        instructions = f"""
{Fore.CYAN}{Style.BRIGHT}═══════════════════════════════════════════════════════════════
                    📚 QUICK START GUIDE 📚
═══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1. Access Gitea Web Interface:{Style.RESET_ALL}
   Open browser: http://{cfg['ip']}:{cfg['http_port']}
   
   {Fore.CYAN}First Time Setup:{Style.RESET_ALL}
   - Click "Sign In" → "Register"
   - Create admin account (first user = admin!)
   - Username: admin
   - Password: (choose strong password)
   - Email: your@email.com

{Fore.YELLOW}2. Add SSH Key:{Style.RESET_ALL}
   a) Generate key (if you don't have one):
      ssh-keygen -t ed25519 -C "your@email.com"
   
   b) Copy public key:
      cat ~/.ssh/id_ed25519.pub
   
   c) In Gitea: Settings → SSH / GPG Keys → Add Key
      Paste your public key there

{Fore.YELLOW}3. Create Your First Repository:{Style.RESET_ALL}
   - In Gitea: Click "+" → New Repository
   - Name: my-first-repo
   - Click "Create Repository"

{Fore.YELLOW}4. Clone & Use:{Style.RESET_ALL}
   git clone ssh://git@{cfg['ip']}:{cfg['ssh_port']}/admin/my-first-repo.git
   cd my-first-repo
   echo "# My Project" >> README.md
   git add README.md
   git commit -m "First commit - may the Force be with this repo"
   git push origin main

{Fore.YELLOW}5. Manage Server:{Style.RESET_ALL}
   sudo /opt/jedi_git/jedi_git_master.py
   
   Key commands:
   - Status check: [2]
   - Create backup: [4] → [1]
   - View logs: [5]
   - Monitor activity: [3]

{Fore.GREEN}{Style.BRIGHT}🌟 The Force is now with your code! 🌟{Style.RESET_ALL}

{Fore.CYAN}Tip: Run this script regularly to monitor your server.
     Set up Telegram notifications in [6] Configuration for alerts!{Style.RESET_ALL}
"""
        print(instructions)
    
    def _checkDockerInstalled(self):
        """Check if Docker is installed - with detailed diagnostics!"""
        print(f"\n{Fore.CYAN}Running diagnostics...{Style.RESET_ALL}\n")
        
        dockerFound = False
        composeFound = False
        
        # Check 1: Docker binary
        print(f"[1/3] Checking Docker binary...")
        try:
            result = subprocess.run(['docker', '--version'], 
                                capture_output=True, 
                                text=True,
                                timeout=5)
            if result.returncode == 0:
                dockerFound = True
                version = result.stdout.strip()
                print(f"  {Fore.GREEN}✓ {version}{Style.RESET_ALL}")
            else:
                print(f"  {Fore.RED}✗ Docker command failed{Style.RESET_ALL}")
                print(f"    Return code: {result.returncode}")
                if result.stderr:
                    print(f"    Error: {result.stderr.strip()}")
        except FileNotFoundError:
            print(f"  {Fore.RED}✗ Docker command not found{Style.RESET_ALL}")
        except subprocess.TimeoutExpired:
            print(f"  {Fore.RED}✗ Docker command timeout{Style.RESET_ALL}")
        except Exception as e:
            print(f"  {Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        
        if not dockerFound:
            print(f"\n{Fore.RED}Docker is not installed!{Style.RESET_ALL}")
            return False
        
        # Check 2: Docker daemon
        print(f"\n[2/3] Checking Docker daemon...")
        try:
            result = subprocess.run(['docker', 'info'], 
                                capture_output=True, 
                                stderr=subprocess.PIPE,
                                timeout=5)
            if result.returncode == 0:
                print(f"  {Fore.GREEN}✓ Docker daemon is running{Style.RESET_ALL}")
            else:
                print(f"  {Fore.YELLOW}⚠️  Docker daemon not responding{Style.RESET_ALL}")
                if b'permission denied' in result.stderr.lower():
                    print(f"    {Fore.CYAN}Hint: Add user to docker group or run as root{Style.RESET_ALL}")
                elif b'cannot connect' in result.stderr.lower():
                    print(f"    {Fore.CYAN}Start with: systemctl start docker{Style.RESET_ALL}")
                # Don't fail - daemon might start during installation
        except Exception as e:
            print(f"  {Fore.YELLOW}⚠️  Could not check daemon: {e}{Style.RESET_ALL}")
        
        # Check 3: Docker Compose (the critical one!)
        print(f"\n[3/3] Checking Docker Compose...")
        
        # Try plugin style first (modern way)
        try:
            result = subprocess.run(['docker', 'compose', 'version'], 
                                capture_output=True,
                                text=True,
                                timeout=5)
            if result.returncode == 0:
                composeFound = True
                version = result.stdout.strip()
                print(f"  {Fore.GREEN}✓ {version}{Style.RESET_ALL}")
            else:
                print(f"  {Fore.RED}✗ Docker Compose plugin not working{Style.RESET_ALL}")
                if result.stderr:
                    stderr_lower = result.stderr.lower()
                    if 'unknown command' in stderr_lower or 'unknown flag' in stderr_lower:
                        print(f"    {Fore.YELLOW}Plugin not installed{Style.RESET_ALL}")
                    else:
                        print(f"    Error: {result.stderr.strip()}")
        except Exception as e:
            print(f"  {Fore.RED}✗ Docker Compose plugin check failed: {e}{Style.RESET_ALL}")
        
        # Fallback: Try standalone docker-compose
        if not composeFound:
            print(f"  {Fore.CYAN}Trying standalone docker-compose...{Style.RESET_ALL}")
            try:
                result = subprocess.run(['docker-compose', '--version'], 
                                    capture_output=True,
                                    text=True,
                                    timeout=5)
                if result.returncode == 0:
                    composeFound = True
                    version = result.stdout.strip()
                    print(f"  {Fore.GREEN}✓ {version} (legacy){Style.RESET_ALL}")
            except FileNotFoundError:
                print(f"  {Fore.RED}✗ Standalone docker-compose not found either{Style.RESET_ALL}")
            except Exception as e:
                print(f"  {Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        
        # Final verdict
        print(f"\n{Fore.CYAN}{'─' * 50}{Style.RESET_ALL}")
        
        if not composeFound:
            print(f"\n{Fore.RED}❌ Docker Compose is NOT installed!{Style.RESET_ALL}")
            print(f"\n{Fore.YELLOW}Install with:{Style.RESET_ALL}")
            print(f"  {Fore.CYAN}sudo apt update{Style.RESET_ALL}")
            print(f"  {Fore.CYAN}sudo apt install docker-compose-plugin{Style.RESET_ALL}")
            print(f"\n{Fore.YELLOW}Or using curl:{Style.RESET_ALL}")
            print(f"  {Fore.CYAN}sudo curl -L \"https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)\" -o /usr/local/bin/docker-compose{Style.RESET_ALL}")
            print(f"  {Fore.CYAN}sudo chmod +x /usr/local/bin/docker-compose{Style.RESET_ALL}")
            print(f"\n{Fore.YELLOW}Then run this script again!{Style.RESET_ALL}")
            return False
        
        print(f"{Fore.GREEN}✓ All checks passed! Ready to install.{Style.RESET_ALL}")
        return True
    
    def _configureFirewall(self):
        """Configure UFW firewall"""
        try:
            subprocess.run(['ufw', '--version'], check=True, 
                          capture_output=True, stderr=subprocess.DEVNULL)
            
            subprocess.run(['ufw', 'allow', 'from', '192.168.100.0/24'], 
                          capture_output=True)
            print(f"{Fore.GREEN}✓ Firewall configured (shields up!){Style.RESET_ALL}")
        except:
            print(f"{Fore.YELLOW}⚠️  UFW not found, skipping firewall (shields down){Style.RESET_ALL}")
    
    def _setupCronJob(self):
        """Setup cron job for monitoring"""
        cronLine   = f"*/5 * * * * root {sys.executable} {Path(__file__).absolute()} monitor --cron >> {LOG_DIR}/monitor.log 2>&1\n"
        cronFile   = Path("/etc/cron.d/jedi_git_monitor")
        
        try:
            cronFile.write_text(cronLine)
            cronFile.chmod(0o644)
            print(f"{Fore.GREEN}✓ Cron job created (sentinel is watching){Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️  Failed to create cron job: {e}{Style.RESET_ALL}")
            print(f"  Manually add to crontab: {cronLine}")
    
    # ===== UNINSTALL =====
    
    def uninstall(self):
        """Complete uninstallation - return to the old ways (but keep the wisdom!)"""
        self._printBox(
            "⚠️  UNINSTALL JEDI GIT SERVER ⚠️\n\n"
            "This will remove:\n"
            "- Docker containers & images\n"
            "- All repository data (gitea/postgres)\n"
            "- Docker compose files\n\n"
            "This will KEEP:\n"
            "+ Backups (safe in archives)\n"
            "+ Logs (for analysis)\n"
            "+ Configuration (for quick reinstall)\n"
            "+ This script itself\n\n"
            "Data removal cannot be undone!",
            Fore.RED
        )
        
        print(f"\n{Fore.YELLOW}The dark side clouds everything. Are you sure?{Style.RESET_ALL}")
        confirm1 = input("Type 'UNINSTALL' to confirm: ").strip()
        if confirm1 != 'UNINSTALL':
            print(f"{Fore.GREEN}Wise decision. The Force remains with you.{Style.RESET_ALL}")
            return
        
        # additional options...
        print(f"\n{Fore.CYAN}Uninstall options:{Style.RESET_ALL}")
        print(f"  [1] Smart uninstall (keep backups, logs, config)")
        print(f"  [2] FULL uninstall (delete EVERYTHING including backups!)")
        mode = input(f"Choice [1]: ").strip() or "1"
        
        if mode == "2":
            confirm2 = input(f"{Fore.RED}FULL UNINSTALL - Delete backups too? Type 'YES': {Style.RESET_ALL}").strip()
            if confirm2 != 'YES':
                print(f"{Fore.GREEN}Switched to smart uninstall.{Style.RESET_ALL}")
                mode = "1"
        
        print(f"\n{Fore.RED}Initiating Order 66...{Style.RESET_ALL}\n")
        
        # Stop and remove containers
        print("[1/6] Stopping containers...")
        if DATA_DIR.exists():
            subprocess.run(['docker', 'compose', 'down', '-v'], cwd=DATA_DIR, 
                        capture_output=True)
            print(f"{Fore.GREEN}✓ Containers destroyed{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️  Data directory not found{Style.RESET_ALL}")
        
        # Remove cron job
        print("[2/6] Removing cron job...")
        cronFile = Path("/etc/cron.d/jedi_git_monitor")
        if cronFile.exists():
            cronFile.unlink()
            print(f"{Fore.GREEN}✓ Sentinel dismissed{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️  Cron job not found{Style.RESET_ALL}")
        
        # Remove data (repositories & database)
        print("[3/6] Removing repository data...")
        dataRemoved = False
        if GITEA_DATA.exists():
            shutil.rmtree(GITEA_DATA)
            dataRemoved = True
        if POSTGRES_DATA.exists():
            shutil.rmtree(POSTGRES_DATA)
            dataRemoved = True
        if COMPOSE_FILE.exists():
            COMPOSE_FILE.unlink()
            dataRemoved = True
        
        if dataRemoved:
            print(f"{Fore.GREEN}✓ Repository data removed{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️  No data to remove{Style.RESET_ALL}")
        
        # Remove Docker images
        print("[4/6] Removing Docker images...")
        subprocess.run(['docker', 'rmi', 'gitea/gitea:1.21'], 
                    capture_output=True)
        subprocess.run(['docker', 'rmi', 'postgres:15-alpine'], 
                    capture_output=True)
        print(f"{Fore.GREEN}✓ Images purged{Style.RESET_ALL}")
        
        # Docker cleanup
        print("[5/6] Docker cleanup...")
        subprocess.run(['docker', 'system', 'prune', '-f'], 
                    capture_output=True)
        print(f"{Fore.GREEN}✓ Cleanup complete{Style.RESET_ALL}")
        
        # Remove everything else if FULL mode
        if mode == "2":
            print("[6/6] FULL CLEANUP - Removing all data...")
            
            itemsToDelete = []
            if BACKUP_DIR.exists() and list(BACKUP_DIR.iterdir()):
                itemsToDelete.append(f"Backups: {len(list(BACKUP_DIR.glob('backup_*')))} found")
            if LOG_DIR.exists() and list(LOG_DIR.iterdir()):
                itemsToDelete.append(f"Logs: {len(list(LOG_DIR.iterdir()))} files")
            if CONFIG_DIR.exists() and list(CONFIG_DIR.iterdir()):
                itemsToDelete.append(f"Configs: {len(list(CONFIG_DIR.iterdir()))} files")
            
            if itemsToDelete:
                print(f"{Fore.YELLOW}  Deleting:{Style.RESET_ALL}")
                for item in itemsToDelete:
                    print(f"    - {item}")
            
            # delete all except this script
            for item in BASE_DIR.iterdir():
                if item.is_file() and item.name == 'jedi_git_master.py':
                    continue  # Зберігаємо скрипт
                elif item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()
            
            print(f"{Fore.RED}✓ Full cleanup complete{Style.RESET_ALL}")
        else:
            print("[6/6] Smart cleanup - preserving wisdom...")
            
            preserved = []
            if BACKUP_DIR.exists():
                backupCount = len(list(BACKUP_DIR.glob('backup_*')))
                if backupCount > 0:
                    preserved.append(f"Backups: {backupCount} preserved")
            
            if LOG_DIR.exists():
                logFiles = list(LOG_DIR.iterdir())
                if logFiles:
                    preserved.append(f"Logs: {len(logFiles)} files preserved")
            
            if CONFIG_FILE.exists():
                preserved.append(f"Config: preserved")
            
            preserved.append(f"Script: {Path(__file__).name} preserved")
            
            if preserved:
                print(f"{Fore.GREEN}  Preserved for reinstall:{Style.RESET_ALL}")
                for item in preserved:
                    print(f"    + {item}")
            
            print(f"{Fore.GREEN}✓ Smart cleanup complete{Style.RESET_ALL}")
        
        # Summary
        print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
        
        if mode == "2":
            print(f"{Fore.RED}Full uninstallation complete. The Jedi Order has fallen.{Style.RESET_ALL}")
            print(f"\n{Fore.YELLOW}To reinstall: sudo python3 {Path(__file__).absolute()}{Style.RESET_ALL}")
        else:
            print(f"{Fore.GREEN}Smart uninstallation complete. The knowledge remains.{Style.RESET_ALL}")
            print(f"\n{Fore.CYAN}Preserved data:{Style.RESET_ALL}")
            print(f"  📦 Backups:  {BACKUP_DIR}")
            print(f"  📜 Logs:     {LOG_DIR}")
            print(f"  ⚙️  Config:   {CONFIG_FILE}")
            print(f"  📝 Script:   {Path(__file__).absolute()}")
            print(f"\n{Fore.GREEN}To reinstall with existing config:{Style.RESET_ALL}")
            print(f"  sudo python3 {Path(__file__).absolute()}")
            print(f"\n{Fore.YELLOW}Your backups and logs are safe!{Style.RESET_ALL}")
        
        print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
    
    # ===== DOCKER OPERATIONS =====
    
    def _getDockerClient(self):
        """Get Docker client"""
        if not self.dockerClient:
            try:
                self.dockerClient = docker.from_env()
            except:
                return None
        return self.dockerClient
    
    def _getContainerStatus(self, containerName):
        """Get container status"""
        client = self._getDockerClient()
        if not client:
            return "Docker unavailable"
        
        try:
            container = client.containers.get(containerName)
            return container.status
        except:
            return "Not found"
    
    def startServices(self):
        """Start Docker services"""
        print(f"\n🚀 Starting services (engaging hyperdrive)...")
        result = subprocess.run(['docker', 'compose', 'up', '-d'], cwd=DATA_DIR, 
                                capture_output=True)
        if result.returncode == 0:
            print(f"{Fore.GREEN}✓ Services started{Style.RESET_ALL}")
            self.sendNotification("Services started - hyperspace jump successful!", "INFO")
            return True
        else:
            print(f"{Fore.RED}✗ Failed to start (hyperdrive malfunction){Style.RESET_ALL}")
            return False
    
    def stopServices(self):
        """Stop Docker services"""
        print(f"\n🛑 Stopping services (dropping out of hyperspace)...")
        result = subprocess.run(['docker', 'compose', 'stop'], cwd=DATA_DIR, 
                                capture_output=True)
        if result.returncode == 0:
            print(f"{Fore.GREEN}✓ Services stopped{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}✗ Failed to stop{Style.RESET_ALL}")
            return False
    
    def restartServices(self):
        """Restart Docker services"""
        print(f"\n🔄 Restarting services (reboot sequence initiated)...")
        subprocess.run(['docker', 'compose', 'restart'], cwd=DATA_DIR, 
                      capture_output=True)
        print(f"{Fore.GREEN}✓ Services restarted (systems nominal){Style.RESET_ALL}")
        self.sendNotification("Services restarted", "INFO")
    
    # ===== MONITORING =====
    
    def monitor(self, cronMode=False):
        """Monitor Git activity - sense disturbances in the Force"""
        if not cronMode:
            print(f"\n{Fore.CYAN}👁️  Security Monitor - Searching for disturbances...{Style.RESET_ALL}\n")
        
        self.lastCheckFile.write_text(json.dumps({"timestamp": datetime.now().isoformat()}))
        
        events = self._parseGiteaLogs()
        
        if not events:
            if not cronMode:
                print(f"{Fore.YELLOW}No disturbances detected. The Force is calm.{Style.RESET_ALL}")
            return
        
        # Process events
        for event in events:
            eventType = event['type']
            
            shouldAlert = False
            
            if eventType == 'push' and self.config['monitoring']['alert_on_push']:
                shouldAlert = True
            elif eventType == 'clone' and self.config['monitoring']['alert_on_clone']:
                shouldAlert = True
            elif eventType == 'login' and self.config['monitoring']['alert_on_login']:
                shouldAlert = True
            elif eventType == 'ssh_key' and self.config['monitoring']['alert_on_ssh_key']:
                shouldAlert = True
            
            if shouldAlert:
                icon = {
                    'push': '📤', 
                    'clone': '📥', 
                    'login': '🔐', 
                    'ssh_key': '🔑'
                }.get(eventType, '•')
                
                message = (f"{icon} {event['description']}\n"
                          f"User: {event['user']}\n"
                          f"IP: {event['ip']}\n"
                          f"Time: {event['time']}")
                
                level = "WARNING" if eventType in ['ssh_key', 'login'] else "INFO"
                self.sendNotification(message, level)
                
                if not cronMode:
                    print(f"{icon} {event['description']}")
        
        if not cronMode:
            print(f"\n{Fore.GREEN}✓ Monitoring complete. Balance restored.{Style.RESET_ALL}")
    
    def _parseGiteaLogs(self):
        """Parse Gitea logs for events"""
        logFile = GITEA_DATA / "log" / "gitea.log"
        if not logFile.exists():
            return []
        
        events       = []
        lastCheckTs  = self._getLastCheckTimestamp()
        
        try:
            with open(logFile, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    match = re.search(r'(\d{4}/\d{2}/\d{2} \d{2}:\d{2}:\d{2})', line)
                    if not match:
                        continue
                    
                    timestamp = datetime.strptime(match.group(1), '%Y/%m/%d %H:%M:%S')
                    
                    if timestamp <= lastCheckTs:
                        continue
                    
                    event = None
                    
                    if 'SSH key added' in line or 'PublicKey created' in line:
                        user = self._extractUser(line)
                        event = {
                            'type': 'ssh_key',
                            'description': 'SSH key added',
                            'user': user,
                            'ip': self._extractIP(line),
                            'time': timestamp.strftime('%Y-%m-%d %H:%M:%S')
                        }
                    
                    elif 'POST /api/internal/hook' in line or 'Git push' in line:
                        user = self._extractUser(line)
                        event = {
                            'type': 'push',
                            'description': 'Git push',
                            'user': user,
                            'ip': self._extractIP(line),
                            'time': timestamp.strftime('%Y-%m-%d %H:%M:%S')
                        }
                    
                    elif 'git-upload-pack' in line:
                        user = self._extractUser(line)
                        event = {
                            'type': 'clone',
                            'description': 'Git clone/pull',
                            'user': user,
                            'ip': self._extractIP(line),
                            'time': timestamp.strftime('%Y-%m-%d %H:%M:%S')
                        }
                    
                    elif 'Successful sign in' in line or 'Started POST /user/login' in line:
                        user = self._extractUser(line)
                        event = {
                            'type': 'login',
                            'description': 'User login',
                            'user': user,
                            'ip': self._extractIP(line),
                            'time': timestamp.strftime('%Y-%m-%d %H:%M:%S')
                        }
                    
                    if event:
                        events.append(event)
        
        except Exception as e:
            pass
        
        return events
    
    def _getLastCheckTimestamp(self):
        """Get last check timestamp"""
        if self.lastCheckFile.exists():
            try:
                data = json.loads(self.lastCheckFile.read_text())
                return datetime.fromisoformat(data['timestamp'])
            except:
                pass
        return datetime.now() - timedelta(days=1)
    
    def _extractUser(self, logLine):
        """Extract username from log"""
        match = re.search(r'user[=:](\w+)', logLine, re.IGNORECASE)
        if match:
            return match.group(1)
        return "unknown"
    
    def _extractIP(self, logLine):
        """Extract IP from log"""
        match = re.search(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', logLine)
        if match:
            return match.group(1)
        return "unknown"
    
    # ===== BACKUP & RESTORE =====
    
    def createBackup(self):
        """Create backup - preserve knowledge for future generations"""
        print(f"\n{Fore.CYAN}💾 Creating Backup (archiving the holocrons)...{Style.RESET_ALL}\n")
        
        diskStats      = shutil.disk_usage(BACKUP_DIR)
        freeSpaceGB    = diskStats.free / (1024**3)
        
        if GITEA_DATA.exists():
            dataSize      = sum(f.stat().st_size for f in GITEA_DATA.rglob('*') if f.is_file())
            dataSizeGB    = dataSize / (1024**3)
            neededSpaceGB = dataSizeGB * 1.5
        else:
            print(f"{Fore.RED}✗ Gitea data not found{Style.RESET_ALL}")
            return False
        
        print(f"💿 Free space: {freeSpaceGB:.1f} GB")
        print(f"📦 Backup size: ~{dataSizeGB:.1f} GB")
        
        if freeSpaceGB < neededSpaceGB:
            self.sendNotification(
                f"❌ Backup SKIPPED - Insufficient disk space!\n"
                f"Free: {freeSpaceGB:.1f} GB | Need: {neededSpaceGB:.1f} GB\n"
                f"The archives are full!",
                "CRITICAL"
            )
            print(f"{Fore.RED}✗ Insufficient space! Clear some backups first.{Style.RESET_ALL}")
            return False
        
        maxBackups = 3 if freeSpaceGB >= 10 else 1
        print(f"📊 Strategy: keep {maxBackups} backup(s)\n")
        
        existingBackups = sorted(BACKUP_DIR.glob("backup_*"), 
                                key=lambda p: p.stat().st_mtime)
        while len(existingBackups) >= maxBackups:
            oldBackup = existingBackups.pop(0)
            print(f"🗑️  Deleting old backup: {oldBackup.name}")
            shutil.rmtree(oldBackup)
        
        timestamp   = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        backupPath  = BACKUP_DIR / f"backup_{timestamp}"
        
        print(f"⏸️  Stopping containers...")
        self.stopServices()
        
        print(f"📦 Copying data (this may take a while)...")
        try:
            backupPath.mkdir()
            
            # Progress simulation for user feedback
            print(f"  → Backing up Gitea data...")
            shutil.copytree(GITEA_DATA, backupPath / "gitea")
            
            print(f"  → Backing up PostgreSQL data...")
            shutil.copytree(POSTGRES_DATA, backupPath / "postgres")
            
            print(f"  → Backing up configs...")
            shutil.copy2(COMPOSE_FILE, backupPath / "docker-compose.yml")
            shutil.copy2(CONFIG_FILE, backupPath / "config.json")
            
        except Exception as e:
            print(f"{Fore.RED}✗ Backup failed: {e}{Style.RESET_ALL}")
            self.startServices()
            return False
        
        print(f"▶️  Starting containers...")
        self.startServices()
        
        print(f"\n{Fore.GREEN}✅ Backup completed: {backupPath.name}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}The knowledge is preserved!{Style.RESET_ALL}")
        
        self.sendNotification(
            f"💾 Backup successful!\n"
            f"Size: {dataSizeGB:.1f} GB\n"
            f"Location: {backupPath.name}", 
            "INFO"
        )
        
        return True
    
    def listBackups(self):
        """List available backups"""
        backups = sorted(BACKUP_DIR.glob("backup_*"), 
                        key=lambda p: p.stat().st_mtime, reverse=True)
        
        if not backups:
            print(f"{Fore.YELLOW}No backups found. The archives are empty.{Style.RESET_ALL}")
            return []
        
        print(f"\n{Fore.CYAN}📦 Available Backups:{Style.RESET_ALL}\n")
        
        for idx, backup in enumerate(backups, 1):
            size = sum(f.stat().st_size for f in backup.rglob('*') if f.is_file())
            sizeGB = size / (1024**3)
            mtime = datetime.fromtimestamp(backup.stat().st_mtime)
            age = datetime.now() - mtime
            
            print(f"  [{idx}] {backup.name}")
            print(f"      Size: {sizeGB:.2f} GB | Age: {age.days}d {age.seconds//3600}h ago")
        
        return backups
    
    def restoreBackup(self, backupPath):
        """Restore from backup"""
        print(f"\n{Fore.YELLOW}⚠️  RESTORE FROM BACKUP ⚠️{Style.RESET_ALL}")
        print(f"This will REPLACE all current data with: {backupPath.name}")
        confirm = input("Type 'YES' to confirm: ").strip()
        
        if confirm != 'YES':
            print(f"{Fore.GREEN}Restore cancelled{Style.RESET_ALL}")
            return False
        
        print(f"\n🔄 Restoring from {backupPath.name}...")
        
        # Stop services
        print("[1/4] Stopping containers...")
        self.stopServices()
        
        # Remove current data
        print("[2/4] Removing current data...")
        if GITEA_DATA.exists():
            shutil.rmtree(GITEA_DATA)
        if POSTGRES_DATA.exists():
            shutil.rmtree(POSTGRES_DATA)
        
        # Restore data
        print("[3/4] Restoring data...")
        try:
            shutil.copytree(backupPath / "gitea", GITEA_DATA)
            shutil.copytree(backupPath / "postgres", POSTGRES_DATA)
            shutil.copy2(backupPath / "docker-compose.yml", COMPOSE_FILE)
            shutil.copy2(backupPath / "config.json", CONFIG_FILE)
        except Exception as e:
            print(f"{Fore.RED}✗ Restore failed: {e}{Style.RESET_ALL}")
            return False
        
        # Start services
        print("[4/4] Starting containers...")
        self.startServices()
        
        print(f"\n{Fore.GREEN}✅ Restore complete! The Force flows again.{Style.RESET_ALL}")
        self.sendNotification(f"Backup restored: {backupPath.name}", "INFO")
        
        return True
    
    # ===== NOTIFICATIONS =====
    
    def sendNotification(self, message, level="INFO"):
        """Send notification via ALL enabled methods - the Force flows through many channels!"""
        notifCfg = self.config['notifications']
        sentCount = 0
        
        # 1. Local log (always)
        if notifCfg['local']['enabled']:
            logFile = LOG_DIR / "notifications.log"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            logEntry = f"[{timestamp}] [{level}] {message}\n"
            
            try:
                with open(logFile, 'a') as f:
                    f.write(logEntry)
                sentCount += 1
            except Exception as e:
                pass  # Don't fail if can't write to log
        
        # 2. Email (якщо enabled)
        if notifCfg['email']['enabled']:
            if self._sendEmail(message, level):
                sentCount += 1
        
        # 3. Telegram (якщо enabled)
        if notifCfg['telegram']['enabled']:
            if self._sendTelegram(message, level):
                sentCount += 1
        
        return sentCount > 0
    
    def _sendTelegram(self, message, level):
        """Send Telegram notification"""
        telegramCfg = self.config['notifications']['telegram']
        
        if not telegramCfg['enabled']:
            return False
        
        token = self.decryptToken(telegramCfg['bot_token_encrypted'])
        if not token:
            return False
        
        chatId = telegramCfg['chat_id']
        
        emoji = {
            'INFO': 'ℹ️',
            'WARNING': '⚠️',
            'CRITICAL': '🔴'
        }.get(level, '•')
        
        fullMessage = f"{emoji} *{level}*\n\n{message}"
        
        try:
            url = f"https://api.telegram.org/bot{token}/sendMessage"
            data = {
                'chat_id': chatId,
                'text': fullMessage,
                'parse_mode': 'Markdown'
            }
            response = requests.post(url, data=data, timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def _sendEmail(self, message, level):
        """Send email notification"""
        emailCfg = self.config['notifications']['email']
        
        if not emailCfg['enabled'] or not emailCfg['to']:
            return False
        
        try:
            import smtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart
            
            emoji = {
                'INFO': 'ℹ️',
                'WARNING': '⚠️',
                'CRITICAL': '🔴'
            }.get(level, '•')
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = emailCfg['from']
            msg['To'] = emailCfg['to']
            msg['Subject'] = f"{emoji} [Jedi Git] {level} Alert"
            
            body = f"""
{message}
---
Sent by Jedi Git Master script
Server: {self.config['git_server']['ip']}
Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Send
            server = smtplib.SMTP(emailCfg['smtp_server'], emailCfg['smtp_port'])
            
            if emailCfg['use_tls']:
                server.starttls()
            
            if emailCfg['smtp_username']:
                password = self.decryptToken(emailCfg['smtp_password_encrypted']) if emailCfg['smtp_password_encrypted'] else ""
                if password:
                    server.login(emailCfg['smtp_username'], password)
            
            server.send_message(msg)
            server.quit()
            
            return True
            
        except Exception as e:
            # Не падаємо, просто логуємо помилку
            logFile = LOG_DIR / "notifications.log"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(logFile, 'a') as f:
                f.write(f"[{timestamp}] [ERROR] Email send failed: {e}\n")
            return False    
    
    def testNotifications(self):
        """Test notification system"""
        print(f"\n{Fore.CYAN}🧪 Testing Notifications...{Style.RESET_ALL}\n")
        
        notifCfg = self.config['notifications']
        
        # Показуємо що увімкнено
        print("Enabled notification channels:")
        if notifCfg['local']['enabled']:
            print(f"  📝 Local log: {Fore.GREEN}✓{Style.RESET_ALL}")
        if notifCfg['email']['enabled']:
            print(f"  📧 Email ({notifCfg['email']['to']}): {Fore.GREEN}✓{Style.RESET_ALL}")
        if notifCfg['telegram']['enabled']:
            print(f"  📱 Telegram: {Fore.GREEN}✓{Style.RESET_ALL}")
        
        print("\nSending test notification...")
        
        sentCount = self.sendNotification(
            "🧪 Test notification from Jedi Git Master\n"
            "If you see this, notifications are working!\n"
            "May the Force be with you!",
            "INFO"
        )
        
        if sentCount:
            print(f"\n{Fore.GREEN}✓ Test notification sent to all enabled channels{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.YELLOW}⚠️  No notifications sent (check if any method is enabled){Style.RESET_ALL}")
    
    # ===== STATUS & STATS =====
    
    def gatherStats(self):
        """Gather system statistics"""
        stats = {
            'docker': {
                'running': False,
                'gitea_status': 'unknown',
                'db_status': 'unknown'
            },
            'repositories': {
                'total': 0,
                'total_size': 0,
                'total_size_human': '0 B',
                'disk_usage_percent': 0.0
            },
            'last_activity': [],
            'daemon': {
                'running': False,
                'last_check': 'Never'
            }
        }
        
        # Docker status
        giteaStatus = self._getContainerStatus('jedi_gitea')
        dbStatus = self._getContainerStatus('jedi_postgres')
        
        stats['docker']['gitea_status'] = giteaStatus
        stats['docker']['db_status'] = dbStatus
        stats['docker']['running'] = (giteaStatus == 'running' and dbStatus == 'running')
        
        # Repository stats
        if GITEA_DATA.exists():
            repoDir = GITEA_DATA / "git" / "repositories"
            if repoDir.exists():
                repos = list(repoDir.rglob("*.git"))
                stats['repositories']['total'] = len(repos)
                
                totalSize = sum(f.stat().st_size for repo in repos 
                              for f in repo.rglob('*') if f.is_file())
                stats['repositories']['total_size'] = totalSize
                
                # Human readable size
                if totalSize < 1024:
                    stats['repositories']['total_size_human'] = f"{totalSize} B"
                elif totalSize < 1024**2:
                    stats['repositories']['total_size_human'] = f"{totalSize/1024:.1f} KB"
                elif totalSize < 1024**3:
                    stats['repositories']['total_size_human'] = f"{totalSize/(1024**2):.1f} MB"
                else:
                    stats['repositories']['total_size_human'] = f"{totalSize/(1024**3):.2f} GB"
        
        # Disk usage
        diskStats = shutil.disk_usage(BASE_DIR)
        stats['repositories']['disk_usage_percent'] = (diskStats.used / diskStats.total) * 100
        
        # Recent activity
        stats['last_activity'] = self._parseGiteaLogs()[:10]
        
        # Daemon status
        if self.lastCheckFile.exists():
            try:
                data = json.loads(self.lastCheckFile.read_text())
                lastCheck = datetime.fromisoformat(data['timestamp'])
                now = datetime.now()
                delta = now - lastCheck
                
                if delta.total_seconds() < 600:  # 10 minutes
                    stats['daemon']['running'] = True
                    stats['daemon']['last_check'] = f"{int(delta.total_seconds() / 60)}m ago"
                else:
                    stats['daemon']['last_check'] = f"{int(delta.total_seconds() / 3600)}h ago"
            except:
                pass
        
        return stats
    
    def showStatus(self):
        """Show detailed status"""
        print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{Style.BRIGHT}📊 JEDI GIT STATUS{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
        
        stats = self.gatherStats()
        
        # Docker
        print(f"{Fore.YELLOW}🐳 Docker Services:{Style.RESET_ALL}")
        giteaColor = Fore.GREEN if stats['docker']['gitea_status'] == 'running' else Fore.RED
        dbColor = Fore.GREEN if stats['docker']['db_status'] == 'running' else Fore.RED
        print(f"  Gitea:      [{giteaColor}●{Style.RESET_ALL}] {stats['docker']['gitea_status']}")
        print(f"  PostgreSQL: [{dbColor}●{Style.RESET_ALL}] {stats['docker']['db_status']}")
        
        # Repositories
        print(f"\n{Fore.YELLOW}📦 Repositories:{Style.RESET_ALL}")
        print(f"  Count: {stats['repositories']['total']}")
        print(f"  Size:  {stats['repositories']['total_size_human']}")
        print(f"  Disk:  {stats['repositories']['disk_usage_percent']:.1f}%")
        
        # System
        print(f"\n{Fore.YELLOW}💻 System:{Style.RESET_ALL}")
        mem = psutil.virtual_memory()
        cpu = psutil.cpu_percent(interval=1)
        print(f"  CPU:    {cpu}%")
        print(f"  Memory: {mem.percent}%")
        
        # Config
        print(f"\n{Fore.YELLOW}⚙️  Configuration:{Style.RESET_ALL}")
        cfg = self.config['git_server']
        print(f"  IP:   {cfg['ip']}")
        print(f"  HTTP: {cfg['http_port']}")
        print(f"  SSH:  {cfg['ssh_port']}")
        
        # Monitoring
        monCfg = self.config['monitoring']
        print(f"\n{Fore.YELLOW}👁️  Monitoring:{Style.RESET_ALL}")
        print(f"  Status: {'Enabled' if monCfg['enabled'] else 'Disabled'}")
        daemonColor = Fore.GREEN if stats['daemon']['running'] else Fore.YELLOW
        print(f"  Daemon: [{daemonColor}●{Style.RESET_ALL}] {stats['daemon']['last_check']}")
        
        print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
    
    # ===== LOGS =====
    
    def viewLogs(self):
        """View system logs"""
        while True:
            print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{Style.BRIGHT}📜 Log Viewer{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
            
            print(f"  {Fore.YELLOW}[1]{Style.RESET_ALL} 📋 Gitea Logs (last 50 lines)")
            print(f"  {Fore.YELLOW}[2]{Style.RESET_ALL} 🗄️  PostgreSQL Logs (last 50 lines)")
            print(f"  {Fore.YELLOW}[3]{Style.RESET_ALL} 🔔 Notification Log")
            print(f"  {Fore.YELLOW}[4]{Style.RESET_ALL} 👁️  Monitor Log")
            print(f"  {Fore.RED}[0]{Style.RESET_ALL} Back")
            
            choice = input(f"\n{Fore.GREEN}Choice: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                print("\n--- Gitea Logs ---")
                subprocess.run(['docker', 'logs', '--tail', '50', 'jedi_gitea'])
                input("\nPress Enter to continue...")
            elif choice == '2':
                print("\n--- PostgreSQL Logs ---")
                subprocess.run(['docker', 'logs', '--tail', '50', 'jedi_postgres'])
                input("\nPress Enter to continue...")
            elif choice == '3':
                logFile = LOG_DIR / "notifications.log"
                if logFile.exists():
                    print(f"\n--- Notification Log (last 50 lines) ---")
                    with open(logFile, 'r') as f:
                        lines = f.readlines()
                        for line in lines[-50:]:
                            print(line.rstrip())
                else:
                    print(f"{Fore.YELLOW}No notification log found{Style.RESET_ALL}")
                input("\nPress Enter to continue...")
            elif choice == '4':
                logFile = LOG_DIR / "monitor.log"
                if logFile.exists():
                    print(f"\n--- Monitor Log (last 50 lines) ---")
                    with open(logFile, 'r') as f:
                        lines = f.readlines()
                        for line in lines[-50:]:
                            print(line.rstrip())
                else:
                    print(f"{Fore.YELLOW}No monitor log found{Style.RESET_ALL}")
                input("\nPress Enter to continue...")
            elif choice == '0':
                break
    
    # ===== CONFIGURATION =====
    
    def configMenu(self):
        """Configuration menu"""
        while True:
            print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{Style.BRIGHT}🔧 Configuration{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
            
            # 🆕 ПОКАЗУЄМО ПОТОЧНУ КОНФІГУРАЦІЮ
            cfg = self.config
            
            # Network
            print(f"{Fore.YELLOW}🌐 Network:{Style.RESET_ALL}")
            print(f"  IP:       {cfg['git_server']['ip']}")
            print(f"  HTTP:     {cfg['git_server']['http_port']}")
            print(f"  SSH:      {cfg['git_server']['ssh_port']}")
            print(f"  Hostname: {cfg['git_server']['hostname']}")
            if cfg['git_server']['admin_username']:
                print(f"  Admin:    {cfg['git_server']['admin_username']} ({cfg['git_server']['admin_email']})")
            
            # Monitoring
            print(f"\n{Fore.YELLOW}👁️  Monitoring:{Style.RESET_ALL}")
            monCfg = cfg['monitoring']
            alerts = []
            if monCfg['alert_on_push']: alerts.append('push')
            if monCfg['alert_on_clone']: alerts.append('clone')
            if monCfg['alert_on_login']: alerts.append('login')
            if monCfg['alert_on_ssh_key']: alerts.append('ssh_key')
            print(f"  Status:   {'Enabled' if monCfg['enabled'] else 'Disabled'}")
            print(f"  Alerts:   {', '.join(alerts) if alerts else 'none'}")
            
            # Notifications
            print(f"\n{Fore.YELLOW}🔔 Notifications:{Style.RESET_ALL}")
            notifCfg = cfg['notifications']
            
            # Email
            emailIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if notifCfg['email']['enabled'] else f"{Fore.RED}✗{Style.RESET_ALL}"
            emailDetails = ""
            if notifCfg['email']['enabled']:
                emailDetails = f" → {notifCfg['email']['to']}"
            print(f"  Email:    [{emailIcon}]{emailDetails}")
            
            # Telegram
            telegramIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if notifCfg['telegram']['enabled'] else f"{Fore.RED}✗{Style.RESET_ALL}"
            telegramDetails = ""
            if notifCfg['telegram']['enabled'] and notifCfg['telegram']['chat_id']:
                telegramDetails = f" → chat {notifCfg['telegram']['chat_id']}"
            print(f"  Telegram: [{telegramIcon}]{telegramDetails}")
            
            # Local
            localIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if notifCfg['local']['enabled'] else f"{Fore.RED}✗{Style.RESET_ALL}"
            print(f"  Local:    [{localIcon}] → {LOG_DIR}/notifications.log")
            
            # Backup
            print(f"\n{Fore.YELLOW}💾 Backup:{Style.RESET_ALL}")
            backupCfg = cfg['backup']
            print(f"  Status:    {'Enabled' if backupCfg['enabled'] else 'Disabled'}")
            print(f"  Max:       {backupCfg['max_backups']} backups")
            print(f"  Retention: {backupCfg['retention_days']} days")
            
            # Menu
            print(f"\n{Fore.CYAN}{'─' * 64}{Style.RESET_ALL}\n")
            print(f"  {Fore.YELLOW}[1]{Style.RESET_ALL} 🌐 Network Settings")
            print(f"  {Fore.YELLOW}[2]{Style.RESET_ALL} 👁️  Monitoring Settings")
            print(f"  {Fore.YELLOW}[3]{Style.RESET_ALL} 📧 Email Notifications")
            print(f"  {Fore.YELLOW}[4]{Style.RESET_ALL} 📱 Telegram Notifications")
            print(f"  {Fore.YELLOW}[5]{Style.RESET_ALL} 💾 Backup Settings")
            print(f"  {Fore.YELLOW}[6]{Style.RESET_ALL} 📄 Show Full Config (JSON)")
            print(f"  {Fore.RED}[0]{Style.RESET_ALL} Back")
            
            choice = input(f"\n{Fore.GREEN}Choice: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                self._configNetwork()
                input("\nPress Enter to continue...")
            elif choice == '2':
                self._configMonitoring()
                input("\nPress Enter to continue...")
            elif choice == '3':
                self._configEmail()
                input("\nPress Enter to continue...")
            elif choice == '4':
                self._configTelegram()
                input("\nPress Enter to continue...")
            elif choice == '5':
                self._configBackup()
                input("\nPress Enter to continue...")
            elif choice == '6':
                # Show detailed JSON with msked passwords
                self._showFullConfig()
                input("\nPress Enter to continue...")
            elif choice == '0':
                break

    def _showFullConfig(self):
        """Show full config in JSON with passwords masked"""
        print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{Style.BRIGHT}📄 Full Configuration (JSON){Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
        
        # Deep copy для маскування паролів
        configCopy = json.loads(json.dumps(self.config))
        
        # Маскуємо чутливі дані
        if configCopy['notifications']['email'].get('smtp_password_encrypted'):
            configCopy['notifications']['email']['smtp_password_encrypted'] = "***ENCRYPTED***"
        
        if configCopy['notifications']['telegram'].get('bot_token_encrypted'):
            configCopy['notifications']['telegram']['bot_token_encrypted'] = "***ENCRYPTED***"
        
        # Виводимо з підсвіткою
        configJson = json.dumps(configCopy, indent=2)
        
        # Додаємо кольори для ключів (простий варіант)
        for line in configJson.split('\n'):
            if '":' in line:
                # Це ключ
                parts = line.split('":', 1)
                print(f"{Fore.CYAN}{parts[0]}\":{Style.RESET_ALL}{parts[1] if len(parts) > 1 else ''}")
            else:
                print(line)
        
        print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Tip: Sensitive data is masked for security{Style.RESET_ALL}")

    def _configNetwork(self):
        """Configure network settings"""
        print(f"\n{Fore.CYAN}🌐 Network Settings{Style.RESET_ALL}\n")
        
        newIp = input(f"Server IP [{self.config['git_server']['ip']}]: ").strip()
        if newIp:
            valid, message = self._validateIP(newIp)
            if valid:
                self.config['git_server']['ip'] = newIp
                print(f"{Fore.GREEN}✓ IP updated{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
        
        newHttp = input(f"HTTP port [{self.config['git_server']['http_port']}]: ").strip()
        if newHttp:
            valid, message = self._validatePort(newHttp, "HTTP port")
            if valid:
                self.config['git_server']['http_port'] = int(newHttp)
                print(f"{Fore.GREEN}✓ HTTP port updated{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
        
        newSsh = input(f"SSH port [{self.config['git_server']['ssh_port']}]: ").strip()
        if newSsh:
            valid, message = self._validatePort(newSsh, "SSH port")
            if valid:
                self.config['git_server']['ssh_port'] = int(newSsh)
                print(f"{Fore.GREEN}✓ SSH port updated{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
        
        self._saveConfig()
        print(f"\n{Fore.YELLOW}⚠️  You'll need to regenerate docker-compose.yml and restart services{Style.RESET_ALL}")
    
    def _configMonitoring(self):
        """Configure monitoring settings"""
        print(f"\n{Fore.CYAN}👁️  Monitoring Settings{Style.RESET_ALL}\n")
        
        monCfg = self.config['monitoring']
        
        print(f"Alert on:")
        pushIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if monCfg['alert_on_push'] else " "
        cloneIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if monCfg['alert_on_clone'] else " "
        loginIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if monCfg['alert_on_login'] else " "
        sshIcon = f"{Fore.GREEN}✓{Style.RESET_ALL}" if monCfg['alert_on_ssh_key'] else " "
        
        print(f"  [p] Push:    [{pushIcon}]")
        print(f"  [c] Clone:   [{cloneIcon}]")
        print(f"  [l] Login:   [{loginIcon}]")
        print(f"  [s] SSH Key: [{sshIcon}]")
        
        print(f"\n{Fore.YELLOW}Toggle alerts (p/c/l/s) or press Enter to skip:{Style.RESET_ALL}")
        toggle = input("Toggle: ").lower()
        
        if 'p' in toggle:
            monCfg['alert_on_push'] = not monCfg['alert_on_push']
            print(f"  Push: {'Enabled' if monCfg['alert_on_push'] else 'Disabled'}")
        if 'c' in toggle:
            monCfg['alert_on_clone'] = not monCfg['alert_on_clone']
            print(f"  Clone: {'Enabled' if monCfg['alert_on_clone'] else 'Disabled'}")
        if 'l' in toggle:
            monCfg['alert_on_login'] = not monCfg['alert_on_login']
            print(f"  Login: {'Enabled' if monCfg['alert_on_login'] else 'Disabled'}")
        if 's' in toggle:
            monCfg['alert_on_ssh_key'] = not monCfg['alert_on_ssh_key']
            print(f"  SSH Key: {'Enabled' if monCfg['alert_on_ssh_key'] else 'Disabled'}")
        
        self._saveConfig()
        print(f"\n{Fore.GREEN}✓ Settings saved{Style.RESET_ALL}")
    
    def _configEmail(self):
        """Configure email notifications"""
        print(f"\n{Fore.CYAN}📧 Email Notifications{Style.RESET_ALL}\n")
        
        emailCfg = self.config['notifications']['email']
        
        print(f"Current status: {'Enabled' if emailCfg['enabled'] else 'Disabled'}")
        if emailCfg['to']:
            print(f"Send to: {emailCfg['to']}")
        
        enable = input(f"\nEnable Email notifications? (yes/no) [{emailCfg['enabled']}]: ").lower()
        
        if enable == 'yes':
            emailCfg['enabled'] = True
            
            # Recipient (default to admin email)
            defaultTo = emailCfg['to'] or self.config['git_server']['admin_email'] or "admin@localhost"
            toEmail = input(f"Send notifications to [{defaultTo}]: ").strip() or defaultTo
            emailCfg['to'] = toEmail
            
            print(f"\n{Fore.YELLOW}SMTP Settings:{Style.RESET_ALL}")
            
            # SMTP Server
            smtp = input(f"SMTP server [{emailCfg['smtp_server']}]: ").strip()
            if smtp:
                emailCfg['smtp_server'] = smtp
            
            # SMTP Port
            port = input(f"SMTP port [{emailCfg['smtp_port']}]: ").strip()
            if port:
                try:
                    emailCfg['smtp_port'] = int(port)
                except:
                    print(f"{Fore.YELLOW}Invalid port, using default{Style.RESET_ALL}")
            
            # From address
            fromAddr = input(f"From address [{emailCfg['from']}]: ").strip()
            if fromAddr:
                emailCfg['from'] = fromAddr
            
            # TLS
            useTls = input(f"Use TLS? (yes/no) [{emailCfg['use_tls']}]: ").lower()
            if useTls in ['yes', 'no']:
                emailCfg['use_tls'] = (useTls == 'yes')
            
            # Authentication
            needAuth = input(f"Requires authentication? (yes/no): ").lower()
            if needAuth == 'yes':
                username = input("SMTP username: ").strip()
                if username:
                    emailCfg['smtp_username'] = username
                    
                    import getpass
                    password = getpass.getpass("SMTP password: ")
                    if password:
                        emailCfg['smtp_password_encrypted'] = self.encryptToken(password)
                        print(f"{Fore.GREEN}✓ Password encrypted and saved{Style.RESET_ALL}")
            
            print(f"\n{Fore.GREEN}✓ Email notifications configured{Style.RESET_ALL}")
            
        elif enable == 'no':
            emailCfg['enabled'] = False
            print(f"{Fore.YELLOW}Email notifications disabled{Style.RESET_ALL}")
        
        self._saveConfig()

    def _configTelegram(self):
        """Configure Telegram notifications"""
        print(f"\n{Fore.CYAN}📱 Telegram Notifications{Style.RESET_ALL}\n")
        
        telegramCfg = self.config['notifications']['telegram']
        
        print(f"Current status: {'Enabled' if telegramCfg['enabled'] else 'Disabled'}")
        
        enable = input(f"Enable Telegram? (yes/no) [{telegramCfg['enabled']}]: ").lower()
        if enable == 'yes':
            telegramCfg['enabled'] = True
            
            print(f"\n{Fore.YELLOW}Setup Instructions:{Style.RESET_ALL}")
            print("1. Open Telegram and search for @BotFather")
            print("2. Send: /newbot")
            print("3. Follow instructions to get your bot token")
            print("4. Get your chat ID from @userinfobot")
            
            token = input("\nBot token: ").strip()
            if token:
                telegramCfg['bot_token_encrypted'] = self.encryptToken(token)
                print(f"{Fore.GREEN}✓ Token encrypted and saved{Style.RESET_ALL}")
            
            chatId = input("Chat ID: ").strip()
            if chatId:
                valid, message = self._validateChatID(chatId)
                if valid:
                    telegramCfg['chat_id'] = chatId
                    print(f"{Fore.GREEN}✓ Chat ID saved{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
            
            # 🆕 НЕ змінюємо method - просто вмикаємо telegram
            
        elif enable == 'no':
            telegramCfg['enabled'] = False
        
        self._saveConfig()
        print(f"{Fore.GREEN}✓ Settings saved{Style.RESET_ALL}")
    
    def _configBackup(self):
        """Configure backup settings"""
        print(f"\n{Fore.CYAN}💾 Backup Settings{Style.RESET_ALL}\n")
        
        backupCfg = self.config['backup']
        
        print(f"Current settings:")
        print(f"  Max backups: {backupCfg['max_backups']}")
        print(f"  Retention:   {backupCfg['retention_days']} days")
        
        newMax = input(f"\nMax backups (1-10) [{backupCfg['max_backups']}]: ").strip()
        if newMax:
            try:
                maxVal = int(newMax)
                if 1 <= maxVal <= 10:
                    backupCfg['max_backups'] = maxVal
                    print(f"{Fore.GREEN}✓ Max backups updated{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}✗ Must be 1-10{Style.RESET_ALL}")
            except:
                print(f"{Fore.RED}✗ Must be a number{Style.RESET_ALL}")
        
        newRetention = input(f"Retention days [{backupCfg['retention_days']}]: ").strip()
        if newRetention:
            try:
                retVal = int(newRetention)
                if retVal > 0:
                    backupCfg['retention_days'] = retVal
                    print(f"{Fore.GREEN}✓ Retention updated{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}✗ Must be > 0{Style.RESET_ALL}")
            except:
                print(f"{Fore.RED}✗ Must be a number{Style.RESET_ALL}")
        
        self._saveConfig()
    
    # ===== BACKUP MENU =====
    
    def backupMenu(self):
        """Backup management menu"""
        while True:
            print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{Style.BRIGHT}💾 Backup Management{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
            
            print(f"  {Fore.YELLOW}[1]{Style.RESET_ALL} 📦 Create Backup")
            print(f"  {Fore.YELLOW}[2]{Style.RESET_ALL} 📋 List Backups")
            print(f"  {Fore.YELLOW}[3]{Style.RESET_ALL} ♻️  Restore Backup")
            print(f"  {Fore.YELLOW}[4]{Style.RESET_ALL} 🗑️  Delete Old Backups")
            print(f"  {Fore.RED}[0]{Style.RESET_ALL} Back")
            
            choice = input(f"\n{Fore.GREEN}Choice: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                self.createBackup()
                input("\nPress Enter to continue...")
            elif choice == '2':
                self.listBackups()
                input("\nPress Enter to continue...")
            elif choice == '3':
                backups = self.listBackups()
                if backups:
                    idx = input(f"\n{Fore.GREEN}Select backup number (or 0 to cancel): {Style.RESET_ALL}").strip()
                    try:
                        idx = int(idx)
                        if 1 <= idx <= len(backups):
                            self.restoreBackup(backups[idx - 1])
                    except:
                        pass
                input("\nPress Enter to continue...")
            elif choice == '4':
                self._deleteOldBackups()
                input("\nPress Enter to continue...")
            elif choice == '0':
                break
    
    def _deleteOldBackups(self):
        """Delete old backups"""
        retentionDays = self.config['backup']['retention_days']
        cutoffDate    = datetime.now() - timedelta(days=retentionDays)
        
        backups = list(BACKUP_DIR.glob("backup_*"))
        deleted = 0
        
        for backup in backups:
            mtime = datetime.fromtimestamp(backup.stat().st_mtime)
            if mtime < cutoffDate:
                print(f"🗑️  Deleting: {backup.name}")
                shutil.rmtree(backup)
                deleted += 1
        
        if deleted > 0:
            print(f"\n{Fore.GREEN}✓ Deleted {deleted} old backup(s){Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}No old backups to delete{Style.RESET_ALL}")
    
    # ===== SERVICE CONTROL =====
    
    def serviceMenu(self):
        """Service control menu"""
        while True:
            print(f"\n{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{Style.BRIGHT}🚀 Service Control{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 64}{Style.RESET_ALL}\n")
            
            giteaStatus = self._getContainerStatus('jedi_gitea')
            dbStatus    = self._getContainerStatus('jedi_postgres')
            
            statusColor = Fore.GREEN if giteaStatus == 'running' else Fore.RED
            print(f"Gitea:      [{statusColor}●{Style.RESET_ALL}] {giteaStatus}")
            print(f"PostgreSQL: [{statusColor}●{Style.RESET_ALL}] {dbStatus}\n")
            
            print(f"  {Fore.YELLOW}[1]{Style.RESET_ALL} ▶️  Start Services")
            print(f"  {Fore.YELLOW}[2]{Style.RESET_ALL} ⏸️  Stop Services")
            print(f"  {Fore.YELLOW}[3]{Style.RESET_ALL} 🔄 Restart Services")
            print(f"  {Fore.YELLOW}[4]{Style.RESET_ALL} 📊 View Container Logs")
            print(f"  {Fore.RED}[0]{Style.RESET_ALL} Back")
            
            choice = input(f"\n{Fore.GREEN}Choice: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                self.startServices()
                input("\nPress Enter to continue...")
            elif choice == '2':
                self.stopServices()
                input("\nPress Enter to continue...")
            elif choice == '3':
                self.restartServices()
                input("\nPress Enter to continue...")
            elif choice == '4':
                print("\n--- Gitea Logs (last 20 lines) ---")
                subprocess.run(['docker', 'logs', '--tail', '20', 'jedi_gitea'])
                print("\n--- PostgreSQL Logs (last 20 lines) ---")
                subprocess.run(['docker', 'logs', '--tail', '20', 'jedi_postgres'])
                input("\nPress Enter to continue...")
            elif choice == '0':
                break
    
    # ===== MAIN MENU =====
    
    def mainMenu(self):
        """Main interactive menu"""
        while True:
            stats           = self.gatherStats()
            dockerStatus    = stats['docker']
            repoStats       = stats['repositories']
            lastActivity    = stats['last_activity']
            daemonStatus    = stats['daemon']
            
            os.system('clear')
            
            print(f"{Fore.CYAN}{Style.BRIGHT}")
            print("╔════════════════════════════════════════════════════════════════╗")
            print("║          🌌 JEDI GIT MASTER CONTROL CENTER 🌌                ║")
            print("║                  May the Source be with you                   ║")
            print("╚════════════════════════════════════════════════════════════════╝")
            print(Style.RESET_ALL)
            
            dockerColor = Fore.GREEN if dockerStatus['running'] else Fore.RED
            dockerIcon  = "●" if dockerStatus['running'] else "○"
            
            print(f"\n📊 {Style.BRIGHT}System Status:{Style.RESET_ALL}")
            print(f"  Docker:     [{dockerColor}{dockerIcon}{Style.RESET_ALL}] "
                  f"{dockerStatus['gitea_status']} / {dockerStatus['db_status']}")
            
            print(f"\n📦 {Style.BRIGHT}Repositories:{Style.RESET_ALL}")
            print(f"  Total: {repoStats['total']} | "
                  f"Size: {repoStats['total_size_human']} | "
                  f"Disk: {repoStats['disk_usage_percent']:.1f}%")
            
            print(f"\n🔥 {Style.BRIGHT}Recent Activity:{Style.RESET_ALL}")
            if lastActivity:
                for activity in lastActivity[:4]:
                    icon = {
                        'push': '📤', 
                        'clone': '📥', 
                        'login': '🔐', 
                        'ssh_key': '🔑'
                    }.get(activity['type'], '•')
                    print(f"  {icon} {activity['user']:10} | "
                          f"{activity['ip']:15} | "
                          f"{activity['description']:15} | "
                          f"{activity['time']}")
            else:
                print(f"  {Fore.YELLOW}No recent activity{Style.RESET_ALL}")
            
            daemonColor = Fore.GREEN if daemonStatus['running'] else Fore.YELLOW
            daemonIcon  = "●" if daemonStatus['running'] else "○"
            print(f"\n🤖 Monitor: [{daemonColor}{daemonIcon}{Style.RESET_ALL}] "
                  f"{daemonStatus['last_check']}")
            
            print(f"\n{Fore.CYAN}{Style.BRIGHT}═══ Main Menu ═══{Style.RESET_ALL}\n")
            print(f"  {Fore.YELLOW}[1]{Style.RESET_ALL} ⚙️  Install & Deploy")
            print(f"  {Fore.YELLOW}[2]{Style.RESET_ALL} 📊 System Status")
            print(f"  {Fore.YELLOW}[3]{Style.RESET_ALL} 👁️  Security Monitor")
            print(f"  {Fore.YELLOW}[4]{Style.RESET_ALL} 💾 Backup Management")
            print(f"  {Fore.YELLOW}[5]{Style.RESET_ALL} 📜 View Logs")
            print(f"  {Fore.YELLOW}[6]{Style.RESET_ALL} 🔧 Configuration")
            print(f"  {Fore.YELLOW}[7]{Style.RESET_ALL} 🚀 Service Control")
            print(f"  {Fore.YELLOW}[8]{Style.RESET_ALL} 🧪 Test Notifications")
            print(f"  {Fore.YELLOW}[9]{Style.RESET_ALL} 🗑️  Uninstall (danger!)")
            print(f"  {Fore.RED}[0]{Style.RESET_ALL} 🚪 Exit")
            
            print(f"\n{Fore.CYAN}{'─' * 64}{Style.RESET_ALL}")
            
            choice = input(f"\n{Fore.GREEN}Jedi Master, your command: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                self.install()
                input("\nPress Enter to continue...")
            elif choice == '2':
                self.showStatus()
                input("\nPress Enter to continue...")
            elif choice == '3':
                self.monitor(cronMode=False)
                input("\nPress Enter to continue...")
            elif choice == '4':
                self.backupMenu()
            elif choice == '5':
                self.viewLogs()
            elif choice == '6':
                self.configMenu()
            elif choice == '7':
                self.serviceMenu()
            elif choice == '8':
                self.testNotifications()
                input("\nPress Enter to continue...")
            elif choice == '9':
                self.uninstall()
                input("\nPress Enter to continue...")
            elif choice == '0':
                print(f"\n{Fore.CYAN}May the Force be with you, always!{Style.RESET_ALL}\n")
                break


def main():
    """Main entry point - the prophecy begins"""
    if os.geteuid() != 0:
        print(f"{Fore.RED}This script must be run as root!{Style.RESET_ALL}")
        print(f"Use: sudo {sys.argv[0]}")
        sys.exit(1)
    
    master = JediGitMaster()
    
    # Command line mode
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == 'install':
            master.install()
        elif command == 'uninstall':
            master.uninstall()
        elif command == 'monitor':
            cronMode = '--cron' in sys.argv
            master.monitor(cronMode=cronMode)
        elif command == 'backup':
            master.createBackup()
        elif command == 'status':
            master.showStatus()
        else:
            print(f"Unknown command: {command}")
            print("Usage: jedi_git_master.py [install|uninstall|monitor|backup|status]")
    else:
        # Interactive menu
        master.mainMenu()


if __name__ == "__main__":
    main()
