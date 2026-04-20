import socket
import sys

def resolve_dns(host: str):
    # 1. Extract the TLD (Top-Level Domain)
    # We split by dot and take the last element of the list
    parts = host.split(".")
    tld = parts[-1]
    print(f"The top-level domain of the host {host} is {tld}")

    # 2. Resolve IP addresses
    try:
        # socket.getaddrinfo returns network information; we only need the IPs
        results = socket.getaddrinfo(host, None)
        
        # Use a set to remove duplicate IP addresses, then convert back to a list
        ips = list(set(res[4][0] for res in results))

        print(f"The host {host} resolved to the following IP address{'es' if len(ips) > 1 else ''}:")
        for ip in ips:
            print(ip)
            
    except socket.gaierror:
        # This block catches errors if the hostname is invalid or unreachable
        print(f"Could not resolve host: {host}")

if __name__ == "__main__":
    # Check command line arguments (sys.argv)
    # sys.argv[0] is the script name, sys.argv[1] should be the hostname
    if len(sys.argv) != 2:
        print(f"Expected exactly one argument, but got {len(sys.argv) - 1}")
        sys.exit(1)
    
    resolve_dns(sys.argv[1])