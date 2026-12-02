#!/usr/bin/env python3
"""Check whether an IP address belongs to one or more CIDR networks.

Usage:
    ./ip_in_cidr.py 192.168.1.25 192.168.1.0/24
    ./ip_in_cidr.py 10.5.5.5 10.0.0.0/8 172.16.0.0/12 192.168.0.0/16
"""
import argparse
import ipaddress
import sys


def main():
    parser = argparse.ArgumentParser(description="Find which CIDR(s) contain an IP address.")
    parser.add_argument("ip", help="IP address to look up")
    parser.add_argument("cidrs", nargs="+", help="one or more CIDR networks")
    args = parser.parse_args()

    try:
        ip = ipaddress.ip_address(args.ip)
        networks = [ipaddress.ip_network(c, strict=False) for c in args.cidrs]
    except ValueError as err:
        sys.exit(f"Error: {err}")

    matches = [n for n in networks if ip.version == n.version and ip in n]
    for net in networks:
        print(f"{ip} in {net}: {net in matches}")

    sys.exit(0 if matches else 1)  # exit code 1 means "not found", handy in shell scripts


if __name__ == "__main__":
    main()
