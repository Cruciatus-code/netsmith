#!/usr/bin/env python3
"""Summarize (aggregate) a list of networks into the smallest set of CIDRs.

Usage:
    ./cidr_summarizer.py 192.168.0.0/24 192.168.1.0/24 192.168.2.0/24 192.168.3.0/24
    ./cidr_summarizer.py -f networks.txt        # one network per line
"""
import argparse
import ipaddress
import sys


def main():
    parser = argparse.ArgumentParser(description="Collapse networks into a summary route list.")
    parser.add_argument("networks", nargs="*", help="networks in CIDR notation")
    parser.add_argument("-f", "--file", help="file with one network per line")
    args = parser.parse_args()

    entries = list(args.networks)
    if args.file:
        try:
            with open(args.file) as handle:
                entries += [line.strip() for line in handle if line.strip() and not line.startswith("#")]
        except OSError as err:
            sys.exit(f"Error: {err}")
    if not entries:
        parser.error("give at least one network or use -f")

    try:
        networks = [ipaddress.ip_network(e, strict=False) for e in entries]
        v4 = [n for n in networks if n.version == 4]
        v6 = [n for n in networks if n.version == 6]
        summary = list(ipaddress.collapse_addresses(v4)) + list(ipaddress.collapse_addresses(v6))
    except ValueError as err:
        sys.exit(f"Error: {err}")

    print(f"{len(networks)} networks summarized into {len(summary)}:")
    for net in summary:
        print(f"  {net}")


if __name__ == "__main__":
    main()
