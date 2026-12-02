#!/usr/bin/env python3
"""DNS lookups: forward (name to IPs) and reverse (IP to name).

Usage:
    ./dns_lookup.py example.com
    ./dns_lookup.py 8.8.8.8
    ./dns_lookup.py example.com google.com 1.1.1.1
    ./dns_lookup.py -f hosts.txt         # one name or IP per line

Uses the system resolver, so results match what your machine sees.
"""
import argparse
import ipaddress
import socket
import sys


def forward_lookup(name):
    infos = socket.getaddrinfo(name, None, proto=socket.IPPROTO_TCP)
    v4 = sorted({i[4][0] for i in infos if i[0] == socket.AF_INET})
    v6 = sorted({i[4][0] for i in infos if i[0] == socket.AF_INET6})
    return v4, v6


def lookup(target):
    try:
        ipaddress.ip_address(target)
    except ValueError:
        v4, v6 = forward_lookup(target)
        print(f"{target}")
        print(f"  A     : {', '.join(v4) if v4 else '-'}")
        print(f"  AAAA  : {', '.join(v6) if v6 else '-'}")
        return True
    hostname, aliases, _ = socket.gethostbyaddr(target)
    print(f"{target}")
    print(f"  PTR   : {hostname}")
    if aliases:
        print(f"  Alias : {', '.join(aliases)}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Resolve hostnames and IP addresses.")
    parser.add_argument("targets", nargs="*", help="hostnames or IP addresses")
    parser.add_argument("-f", "--file", help="file with one hostname or IP per line")
    args = parser.parse_args()

    targets = list(args.targets)
    if args.file:
        try:
            with open(args.file) as handle:
                targets += [l.strip() for l in handle if l.strip() and not l.startswith("#")]
        except OSError as err:
            sys.exit(f"Error: {err}")
    if not targets:
        parser.error("give at least one hostname/IP or use -f")

    failures = 0
    for target in targets:
        try:
            lookup(target)
        except (socket.gaierror, socket.herror) as err:
            print(f"{target}\n  Error : {err.strerror or err}")
            failures += 1
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
