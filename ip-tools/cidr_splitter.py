#!/usr/bin/env python3
"""Split a CIDR network into smaller subnets.

Usage:
    ./cidr_splitter.py 192.168.0.0/24 --prefix 26
    ./cidr_splitter.py 10.0.0.0/16 --count 4
"""
import argparse
import ipaddress
import math
import sys


def main():
    parser = argparse.ArgumentParser(description="Split a network into smaller subnets.")
    parser.add_argument("network", help="network to split, e.g. 192.168.0.0/24")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--prefix", type=int, help="new prefix length, e.g. 26")
    group.add_argument("--count", type=int, help="number of equal subnets wanted (power of 2)")
    args = parser.parse_args()

    try:
        net = ipaddress.ip_network(args.network, strict=False)
        if args.count:
            if args.count < 1 or args.count & (args.count - 1):
                raise ValueError("--count must be a power of 2 (2, 4, 8, ...)")
            new_prefix = net.prefixlen + int(math.log2(args.count))
        else:
            new_prefix = args.prefix
        subnets = list(net.subnets(new_prefix=new_prefix))
    except ValueError as err:
        sys.exit(f"Error: {err}")

    print(f"{net} split into {len(subnets)} x /{new_prefix}:")
    for subnet in subnets:
        print(f"  {subnet}  ({subnet.num_addresses} addresses)")


if __name__ == "__main__":
    main()
