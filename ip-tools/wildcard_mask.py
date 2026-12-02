#!/usr/bin/env python3
"""Convert a CIDR or subnet mask to a wildcard mask (as used in ACLs and OSPF).

Usage:
    ./wildcard_mask.py 192.168.1.0/24
    ./wildcard_mask.py 255.255.255.192
    ./wildcard_mask.py 26
"""
import ipaddress
import sys


def main():
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} <ip/cidr | subnet mask | prefix length>")

    value = sys.argv[1]
    try:
        if "/" in value:
            net = ipaddress.IPv4Network(value, strict=False)
        elif "." in value:
            net = ipaddress.IPv4Network(f"0.0.0.0/{value}")
        else:
            net = ipaddress.IPv4Network(f"0.0.0.0/{int(value)}")
    except ValueError as err:
        sys.exit(f"Error: {err}")

    print(f"Prefix length: /{net.prefixlen}")
    print(f"Subnet mask:   {net.netmask}")
    print(f"Wildcard mask: {net.hostmask}")
    if "/" in value:
        print(f"ACL entry:     {net.network_address} {net.hostmask}")


if __name__ == "__main__":
    main()
