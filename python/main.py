import ipaddress
import re
from subprocess import DEVNULL, STDOUT, check_call, CalledProcessError
import concurrent.futures

# Take an IP address or subnet as an input
# Make a list of each IP address
# Ping each IP address
# Display if each IP address is alive or down

quit = False

def pingHosts(ip):
    while not quit:
        try:
            check_call(['ping', '-c', '1', f"{ip}"], stdout=DEVNULL, stderr=STDOUT)
            print(f"{ip} is alive!")
        except CalledProcessError:
            print(f"{ip} is not reachable!")

cidrRegex = re.compile(r'^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])/(3[0-2]|[12]?[0-9])$')

print("Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")
inputAddress = input()

if not cidrRegex.match(inputAddress):
    print("Invalid IP address format. Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")

network = ipaddress.ip_network(inputAddress)

try:
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        executor.map(pingHosts, network)
        executor.shutdown()

        print("Done!")
except KeyboardInterrupt:
    quit = True
