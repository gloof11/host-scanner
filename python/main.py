import ipaddress
import re
from subprocess import DEVNULL, STDOUT, check_call, CalledProcessError
import concurrent.futures
import multiprocessing
import argparse
from colorama import init, Fore
init(autoreset=True)

# Take an IP address or subnet as an input
# Make a list of each IP address
# Ping each IP address
# Display if each IP address is alive or down

def pingHosts(ip):
    try:
        check_call(['ping', '-c', '1', f"{ip}"], stdout=DEVNULL, stderr=STDOUT)
        if args.live == True:
            print(Fore.GREEN + f"{ip} is alive!")
        # return (f"{ip} is alive!")
        return ip
    except CalledProcessError:
        if args.live == True:
            print(Fore.RED + f"{ip} is not reachable!")
        # return (f"{ip} is not reachable!")
        pass

parser = argparse.ArgumentParser(description="Scan a subnet or IP address")
parser.add_argument('--workers', type=int, help="Provide the max number of workers")
parser.add_argument('-l', "--live", help="Show a live output of pings", action="store_true")
args = parser.parse_args()

if not args.workers == None:
    maxThreads = args.workers
else:
    maxThreads = multiprocessing.cpu_count()

cidrRegex = re.compile(r'^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])/(3[0-2]|[12]?[0-9])$')

print("Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")
inputAddress = input()

if not cidrRegex.match(inputAddress):
    print("Invalid IP address format. Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")

network = ipaddress.ip_network(inputAddress)

print(f"Currently scanning all networks in {inputAddress} subnet. Please wait.")

with concurrent.futures.ThreadPoolExecutor(max_workers=maxThreads) as executor:
    try:
            results = executor.map(pingHosts, network)
            executor.shutdown()

            activeHosts = list(results)

            while None in activeHosts:
                activeHosts.remove(None)

            activeHosts = sorted(activeHosts, key=ipaddress.IPv4Address)

            if not args.live == True:
                for ip in activeHosts:
                    if not ip == None:
                        print(Fore.GREEN + str(ip))

            print("Done!")
    except KeyboardInterrupt:
        print("Exiting!")
        executor.shutdown(cancel_futures=True)
