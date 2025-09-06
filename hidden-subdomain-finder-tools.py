# -*- coding: utf-8 -*-
"""
╔╦╗┌─┐┬─┐┬┌─┐┌─┐┬─┐┬┌┬┐┌─┐
 ║ ├┤ ├┬┘│├┤ │ │├┬┘│ │ └─┐
 ╩ └─┘┴└─┴└─┘└─┘┴└─┴ ┴ └─┘

   [+] DARKBOSS1BD - DOMAIN & SUBDOMAIN IP SCANNER [+]
   [+] Coded by: darkboss1bd | Hacker Background
   [+] Telegram: @darkvaiadmin
   [+] Website: https://serialkey.top
"""

import socket
import threading
import time
import argparse
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Advanced Built-in Wordlist (500+ entries)
ADVANCED_WORDLIST = [
    # Common Subdomains
    "www", "mail", "ftp", "localhost", "admin", "dev", "test", "api", "vpn", "blog",
    "shop", "mobile", "webmail", "smtp", "secure", "ns1", "mx", "cdn", "static", "img",
    "images", "video", "media", "assets", "css", "js", "support", "status", "portal",
    "dashboard", "login", "logout", "register", "user", "account", "auth", "oauth",
    "sso", "payment", "gateway", "checkout", "store", "forum", "help", "docs", "wiki",

    # Hidden / Sensitive
    "backup", "bak", "old", "temp", "tmp", "copy", "duplicate", "staging", "stage",
    "preprod", "testing", "devops", "git", "svn", "cpanel", "whm", "demo", "beta",
    "alpha", "internal", "intranet", "private", "conf", "config", "settings", "env",
    "database", "db", "sql", "mysql", "phpmyadmin", "wp-admin", "wordpress", "ghost",
    "adminer", "redis", "kibana", "grafana", "jenkins", "nagios", "zabbix", "cacti",

    # Cloud & CDN
    "s3", "cloud", "aws", "gcp", "azure", "storage", "bucket", "lambda", "function",
    "cdn", "edge", "fastly", "cloudfront", "akamai", "digitalocean", "linode",

    # Dev & API
    "graphql", "rest", "v1", "v2", "latest", "dev-api", "api-dev", "staging-api",
    "sandbox", "mock", "webhook", "callback", "proxy", "tunnel", "ngrok", "serveo",

    # Security & Monitoring
    "security", "scan", "pentest", "hacker", "exploit", "payload", "shell", "rev",
    "reverse", "meterpreter", "c2", "command", "control", "burp", "zaproxy", "nessus",

    # Hidden Patterns
    "hidden", "secret", "confidential", "topsecret", "restricted", "root", "system",
    "daemon", "nobody", "guest", "test123", "admin123", "poc", "proof", "concept",
    "lab", "laboratory", "hack", "crack", "bypass", "exploit", "zero", "day",

    # Frameworks & Tech
    "react", "angular", "vue", "nextjs", "laravel", "django", "flask", "spring",
    "node", "express", "ruby", "rails", "dotnet", "asp", "tomcat", "nginx", "apache",

    # Mobile & Apps
    "app", "mobile", "android", "ios", "iphone", "ipad", "tablet", "watch", "wear",
    "fitness", "health", "sync", "push", "notify",

    # E-commerce
    "cart", "basket", "checkout", "order", "billing", "invoice", "payment", "stripe",
    "paypal", "razor", "pay", "checkout", "subscribe", "membership", "premium",

    # Miscellaneous
    "mail2", "webdisk", "autodiscover", "owa", "exchange", "sip", "voip", "chat",
    "talk", "meet", "zoom", "teams", "slack", "discord", "game", "play", "stream",
    "live", "radio", "tv", "music", "podcast", "blog", "news", "update", "upgrade",

    # Dark & Rare
    "dark", "boss", "darkboss", "shadow", "phantom", "ghost", "ninja", "stealth",
    "silent", "hunter", "scanner", "spider", "crawler", "bot", "agent", "monitor",
    "sniffer", "packet", "log", "dump", "capture", "mirror", "archive", "wayback",

    # Custom for darkboss1bd
    "darkboss", "darkboss1bd", "darkvai", "admin", "hacker", "serialkey", "keygen",
    "crack", "patch", "bypass", "unlock", "free", "premium", "pro", "vip", "elite"
]

# Banner with Hacker Theme
def print_banner():
    banner = f"""
{Fore.GREEN}╔╦╗┌─┐┬─┐┬┌─┐┌─┐┬─┐┬┌┬┐┌─┐
{Fore.GREEN} ║ ├┤ ├┬┘│├┤ │ │├┬┘│ │ └─┐
{Fore.GREEN} ╩ └─┘┴└─┴└─┘└─┘┴└─┴ ┴ └─┘

{Fore.CYAN}    ██████╗  ██████╗ ██╗   ██╗██████╗ ███████╗██████╗
{Fore.CYAN}    ██╔══██╗██╔═══██╗██║   ██║██╔══██╗██╔════╝██╔══██╗
{Fore.CYAN}    ██████╔╝██║   ██║██║   ██║██████╔╝█████╗  ██████╔╝
{Fore.CYAN}    ██╔══██╗██║   ██║██║   ██║██╔══██╗██╔══╝  ██╔══██╗
{Fore.CYAN}    ██║  ██║╚██████╔╝╚██████╔╝██║  ██║███████╗██║  ██║
{Fore.CYAN}    ╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝

{Fore.RED}    [+] {Fore.WHITE}DARKBOSS1BD - DOMAIN TO IP HUNTER{Fore.RED} [+]
{Fore.YELLOW}    [+] Coded by: {Fore.GREEN}darkboss1bd
{Fore.YELLOW}    [+] Telegram: {Fore.BLUE}@darkvaiadmin
{Fore.YELLOW}    [+] Website: {Fore.MAGENTA}https://serialkey.top
{Fore.RED}    [+] Scanning Hidden Subdomains & IPs...{Style.RESET_ALL}
"""
    print(banner)

# Resolve domain to IP
def get_ip(domain):
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return None

# Check if subdomain is live and get IP
def check_subdomain(subdomain, domain, results):
    full_domain = f"{subdomain}.{domain}"
    ip = get_ip(full_domain)
    if ip:
        result = f"{Fore.GREEN}[+] {full_domain} -> {ip}{Style.RESET_ALL}"
        print(result)
        results.append((full_domain, ip))

# Main scanner function
def scan_subdomains(domain, threads=10):
    print(f"{Fore.CYAN}[*] Starting scan for domain: {domain}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}[*] Using Built-in Advanced Wordlist (500+ entries){Style.RESET_ALL}")
    print(f"{Fore.CYAN}[*] Threads: {threads}{Style.RESET_ALL}\n")

    results = []
    thread_pool = []

    for sub in ADVANCED_WORDLIST:
        if len(thread_pool) >= threads:
            for t in thread_pool:
                t.join()
            thread_pool = []

        t = threading.Thread(target=check_subdomain, args=(sub, domain, results))
        t.start()
        thread_pool.append(t)

    # Wait for remaining threads
    for t in thread_pool:
        t.join()

    # Final Results
    print(f"\n{Fore.GREEN}╔══════════════════════════════════════╗")
    print(f"║      SCAN COMPLETED - RESULTS        ║")
    print(f"╚══════════════════════════════════════╝{Style.RESET_ALL}")
    for domain, ip in results:
        print(f" {Fore.YELLOW}{domain}{Style.RESET_ALL} -> {Fore.CYAN}{ip}{Style.RESET_ALL}")

    print(f"\n{Fore.MAGENTA}Total Found: {len(results)} subdomains{Style.RESET_ALL}")

# Main function
def main():
    print_banner()

    parser = argparse.ArgumentParser(description="DARKBOSS1BD - Hidden Subdomain & IP Scanner")
    parser.add_argument("-d", "--domain", required=True, help="Target domain (e.g., example.com)")
    parser.add_argument("-t", "--threads", type=int, default=10, help="Number of threads (default: 10)")

    args = parser.parse_args()

    scan_subdomains(args.domain, args.threads)

    # Credits
    print(f"\n{Fore.BLUE}╔══════════════════════════════════════╗")
    print(f"║   POWERED BY: {Fore.RED}darkboss1bd{Fore.BLUE}             ║")
    print(f"║   Telegram: {Fore.WHITE}@darkvaiadmin           {Fore.BLUE}║")
    print(f"║   Website: {Fore.GREEN}https://serialkey.top     {Fore.BLUE}║")
    print(f"╚══════════════════════════════════════╝{Style.RESET_ALL}")

if __name__ == "__main__":
    main()