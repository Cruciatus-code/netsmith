#!/usr/bin/env python3
"""TCP port checker (a tiny nmap-style connect scan).

Usage:
    ./port_check.py 192.168.1.1                      # common ports
    ./port_check.py example.com -p 22,80,443
    ./port_check.py 10.0.0.5 -p 1-1024 --timeout 0.5
    ./port_check.py 10.0.0.5 -p 8000-8010,22 --show-closed

Only scan hosts you own or are authorized to test.
"""
import argparse
import socket
import sys
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 161, 389, 443, 445, 993, 995,
                1433, 3306, 3389, 5432, 8080, 8443]


def parse_ports(text):
    """Turn '22,80,8000-8002' into [22, 80, 8000, 8001, 8002]."""
    ports = set()
    for part in text.replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            start, end = (int(x) for x in part.split("-", 1))
            if start > end:
                raise ValueError(f"Invalid range '{part}'")
            ports.update(range(start, end + 1))
        else:
            ports.add(int(part))
    bad = [p for p in ports if not 1 <= p <= 65535]
    if bad:
        raise ValueError(f"Ports must be 1-65535, got: {sorted(bad)}")
    return sorted(ports)


def check_port(host, port, timeout):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return port, True
    except OSError:
        return port, False


def service_name(port):
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def main():
    parser = argparse.ArgumentParser(description="Check which TCP ports are open on a host.")
    parser.add_argument("host", help="hostname or IP address")
    parser.add_argument("-p", "--ports", help='ports, e.g. "22,80,443" or "1-1024" (default: common ports)')
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds per port (default 1)")
    parser.add_argument("--workers", type=int, default=100, help="parallel connections (default 100)")
    parser.add_argument("--show-closed", action="store_true", help="also list closed/filtered ports")
    args = parser.parse_args()

    try:
        ports = parse_ports(args.ports) if args.ports else COMMON_PORTS
        ip = socket.gethostbyname(args.host)
    except (ValueError, socket.gaierror) as err:
        sys.exit(f"Error: {err}")

    print(f"Scanning {args.host} ({ip}), {len(ports)} ports ...")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda p: check_port(ip, p, args.timeout), ports))

    open_ports = [p for p, is_open in results if is_open]
    print(f"{'PORT':<8}{'STATE':<10}SERVICE")
    for port, is_open in results:
        if is_open:
            print(f"{port:<8}{'open':<10}{service_name(port)}")
        elif args.show_closed:
            print(f"{port:<8}{'closed':<10}{service_name(port)}")
    print(f"{len(open_ports)} open, {len(ports) - len(open_ports)} closed or filtered.")


if __name__ == "__main__":
    main()
