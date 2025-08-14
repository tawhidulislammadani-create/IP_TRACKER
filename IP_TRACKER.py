#import requests
#import socket
#import sys

# Color Setup
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def banner():
    ascii_banner = r"""
  
  
 
 $$$$$$\  $$\      $$\  $$$$$$\  $$$$$$$\  
$$  __$$\ $$$\    $$$ |$$  __$$\ $$  __$$\ 
$$ /  $$ |$$$$\  $$$$ |$$ /  $$ |$$ |  $$ |
$$ |  $$ |$$\$$\$$ $$ |$$ |  $$ |$$$$$$$  |
$$ |  $$ |$$ \$$$  $$ |$$ |  $$ |$$  __$$< 
$$ |  $$ |$$ |\$  /$$ |$$ |  $$ |$$ |  $$ |
 $$$$$$  |$$ | \_/ $$ | $$$$$$  |$$ |  $$ |
 \______/ \__|     \__| \______/ \__|  \__|    
    """
    print(f"{CYAN}{ascii_banner}{RESET}")
    print(f"{GREEN}     Advanced IP Tracker by Omor{RESET}")
    print(f"{CYAN}     GitHub: https://github.com/omorfatuk{RESET}\n")

def get_ip_info(ip):
    url = f"http://ip-api.com/json/{ip}?fields=status,message,query,country,regionName,city,zip,lat,lon,timezone,isp,org,as,reverse,mobile,proxy"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
    except requests.RequestException as e:
        print(f"{RED}[!] Network error: {e}{RESET}")
        return
    except ValueError:
        print(f"{RED}[!] Invalid JSON response.{RESET}")
        return

    if data["status"] == "success":
        print(f"\n{YELLOW}--- IP Information ---{RESET}")
        print(f"{GREEN}IP          : {RESET}{data['query']}")
        print(f"{GREEN}Country     : {RESET}{data['country']}")
        print(f"{GREEN}Region      : {RESET}{data['regionName']}")
        print(f"{GREEN}City        : {RESET}{data['city']}")
        print(f"{GREEN}ZIP Code    : {RESET}{data['zip']}")
        print(f"{GREEN}Timezone    : {RESET}{data['timezone']}")
        print(f"{GREEN}ISP         : {RESET}{data['isp']}")
        print(f"{GREEN}Org         : {RESET}{data['org']}")
        print(f"{GREEN}AS Info     : {RESET}{data['as']}")
        print(f"{GREEN}Reverse DNS : {RESET}{data['reverse']}")
        print(f"{GREEN}Mobile User : {RESET}{data['mobile']}")
        print(f"{GREEN}Using Proxy : {RESET}{data['proxy']}")
        print(f"{GREEN}Lat/Lon     : {RESET}{data['lat']}, {data['lon']}")
        print(f"{GREEN}Map Link    : {RESET}https://maps.google.com/?q={data['lat']},{data['lon']}")
    else:
        print(f"{RED}[!] Error: {data['message']}{RESET}")

def main():
    while True:
        banner()
        print(f"{YELLOW}1.{RESET} Track by IP Address")
        print(f"{YELLOW}2.{RESET} Track by Domain Name")
        print(f"{YELLOW}3.{RESET} Exit\n")

        choice = input(f"{GREEN}Select an option: {RESET}").strip()

        if choice == "1":
            target_ip = input(f"{GREEN}Enter IP: {RESET}").strip()
            get_ip_info(target_ip)
        elif choice == "2":
            domain = input(f"{GREEN}Enter domain (example.com): {RESET}").strip()
            try:
                ip = socket.gethostbyname(domain)
                print(f"{CYAN}Resolved IP: {RESET}{ip}")
                get_ip_info(ip)
            except socket.gaierror:
                print(f"{RED}[!] Could not resolve domain.{RESET}")
        elif choice == "3":
            print(f"{CYAN}Goodbye!{RESET}")
            sys.exit()
        else:
            print(f"{RED}[!] Invalid choice. Try again.{RESET}")

        again = input(f"\n{YELLOW}Do you want to track another? (y/n): {RESET}").lower()
        if again != "y":
            print(f"{CYAN}Goodbye!{RESET}")
            break

if name == "main":
    main()