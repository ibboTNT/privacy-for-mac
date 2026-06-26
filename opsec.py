#!/usr/bin/env python3

import os
import sys
import subprocess

# ANSI color codes
RED     = "\033[91m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
CYAN    = "\033[96m"
PURPLE  = "\033[95m"
WHITE   = "\033[97m"
DIM     = "\033[2m"
BOLD    = "\033[1m"
RESET   = "\033[0m"

def clear():
    os.system("clear")

def print_banner():
    banner = f"""
{RED}{BOLD}
 ██████╗ ██████╗ ███████╗███████╗ ██████╗
██╔═══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
██║   ██║██████╔╝███████╗█████╗  ██║
██║   ██║██╔═══╝ ╚════██║██╔══╝  ██║
╚██████╔╝██║     ███████║███████╗╚██████╗
 ╚═════╝ ╚═╝     ╚══════╝╚══════╝ ╚═════╝
{RESET}"""
    print(banner)
    print(f"{DIM}{WHITE}  ══════════════════════════════════════════════════{RESET}")
    print(f"{CYAN}{BOLD}           [ Privacy & Anonymity Toolkit ]          {RESET}")
    print(f"{DIM}{WHITE}  ══════════════════════════════════════════════════{RESET}\n")

def print_menu():
    print(f"{WHITE}{BOLD}  Select an application to launch:{RESET}\n")
    print(f"  {GREEN}{BOLD}[1]{RESET}  {WHITE}🧅  OnionShare   {RESET}{DIM}— Anonymous file sharing{RESET}")
    print(f"  {GREEN}{BOLD}[2]{RESET}  {WHITE}🌐  Tor Browser  {RESET}{DIM}— Anonymous web browsing{RESET}")
    print(f"  {GREEN}{BOLD}[3]{RESET}  {WHITE}🔒  ProtonVPN    {RESET}{DIM}— Encrypted VPN tunnel{RESET}")
    print(f"  {CYAN}{BOLD}[4]{RESET}  {WHITE}💻  UTM          {RESET}{DIM}— Virtual machine manager{RESET}")
    print(f"  {CYAN}{BOLD}[5]{RESET}  {WHITE}🦁  Brave        {RESET}{DIM}— Privacy-focused browser{RESET}")
    print(f"  {CYAN}{BOLD}[6]{RESET}  {WHITE}🛡️   Mullvad VPN  {RESET}{DIM}— No-logs VPN service{RESET}")
    print(f"  {CYAN}{BOLD}[7]{RESET}  {WHITE}☁️   CF Warp      {RESET}{DIM}— Cloudflare privacy proxy{RESET}")
    print(f"  {PURPLE}{BOLD}[8]{RESET}  {WHITE}🎮  Discord      {RESET}{DIM}— Voice & text chat{RESET}")
    print(f"  {PURPLE}{BOLD}[9]{RESET}  {WHITE}🐬  qFlipper     {RESET}{DIM}— Flipper Zero companion{RESET}")
    print(f"  {CYAN}{BOLD}[10]{RESET} {WHITE}🌿  Mullvad Browser{RESET}{DIM}— No-tracking browser by Mullvad{RESET}")
    print(f"  {RED}{BOLD}[q]{RESET}  {WHITE}    Quit\n{RESET}")
    print(f"{DIM}{WHITE}  ══════════════════════════════════════════════════{RESET}\n")

def open_app(app_name):
    """Try to open a macOS app by name using 'open -a'."""
    try:
        result = subprocess.run(
            ["open", "-a", app_name],
            capture_output=True, text=True
        )
        return result.returncode == 0
    except Exception:
        return False

def launch(label, names, url):
    print(f"\n  {CYAN}Launching {label}...{RESET}")
    for name in names:
        if open_app(name):
            print(f"  {GREEN}✔ {label} opened successfully.{RESET}\n")
            return
    print(f"  {RED}✘ Could not open {label}.{RESET}")
    print(f"  {YELLOW}  → Make sure {label} is installed in /Applications.{RESET}")
    print(f"  {YELLOW}  → Download: {url}{RESET}\n")

def main():
    apps = {
        "1": ("OnionShare",    ["OnionShare", "onionshare"],                        "https://onionshare.org"),
        "2": ("Tor Browser",   ["Tor Browser", "TorBrowser"],                       "https://www.torproject.org"),
        "3": ("ProtonVPN",     ["ProtonVPN", "Proton VPN"],                         "https://protonvpn.com"),
        "4": ("UTM",           ["UTM"],                                              "https://mac.getutm.app"),
        "5": ("Brave Browser", ["Brave Browser"],                                   "https://brave.com"),
        "6": ("Mullvad VPN",   ["Mullvad VPN", "MullvadVPN", "Mullvad"],            "https://mullvad.net"),
        "7": ("Cloudflare WARP",["Cloudflare WARP", "WARP", "1.1.1.1"],            "https://1.1.1.1"),
        "8": ("Discord",       ["Discord"],                                          "https://discord.com"),
        "9": ("qFlipper",      ["qFlipper", "QFlipper", "Qflipper"],               "https://flipperzero.one/update"),
        "10": ("Mullvad Browser", ["Mullvad Browser", "MullvadBrowser"],           "https://mullvad.net/en/browser"),
    }

    while True:
        clear()
        print_banner()
        print_menu()

        try:
            choice = input(f"  {BOLD}{WHITE}Enter choice: {RESET}").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print(f"\n\n  {DIM}Goodbye.{RESET}\n")
            sys.exit(0)

        if choice in apps:
            label, names, url = apps[choice]
            launch(label, names, url)
        elif choice in ("q", "quit", "exit"):
            print(f"\n  {DIM}Goodbye.{RESET}\n")
            sys.exit(0)
        else:
            print(f"\n  {RED}  Invalid choice. Enter a number 1–10 or q to quit.{RESET}\n")

        input(f"  {DIM}Press Enter to return to menu...{RESET}")

if __name__ == "__main__":
    main()
