#!/usr/bin/env python3
"""Ping sweep: find which hosts in a network respond to ICMP echo.

Usage:
    ./ping_sweep.py 192.168.1.0/24
    ./ping_sweep.py 10.0.0.0/28 --timeout 2 --workers 50

Uses the system `ping` command, so it works on Linux, macOS and Windows.
Only scan networks you own or are authorized to test.
"""
import argparse
import ipaddress
import platform
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

MAX_HOSTS = 4096


def ping_command(ip, timeout):
    system = platform.system().lower()
    if system == "windows":
        return ["ping", "-n", "1", "-w", str(int(timeout * 1000)), ip]
    if system == "darwin":  # macOS -W is in milliseconds
        return ["ping", "-c", "1", "-W", str(int(timeout * 1000)), ip]
    return ["ping", "-c", "1", "-W", str(max(1, int(timeout))), ip]  # Linux -W is in seconds


def is_alive(ip, timeout):
    try:
        result = subprocess.run(
            ping_command(str(ip), timeout),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=timeout + 2,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return ip, False
    return ip, result.returncode == 0


def main():
    parser = argparse.ArgumentParser(description="Ping every host in a network.")
    parser.add_argument("network", help="network in CIDR notation, e.g. 192.168.1.0/24")
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds to wait per host (default 1)")
    parser.add_argument("--workers", type=int, default=100, help="parallel pings (default 100)")
    parser.add_argument("--force", action="store_true", help=f"allow more than {MAX_HOSTS} hosts")
    args = parser.parse_args()

    try:
        net = ipaddress.ip_network(args.network, strict=False)
    except ValueError as err:
        sys.exit(f"Error: {err}")

    hosts = list(net.hosts()) or [net.network_address]
    if len(hosts) > MAX_HOSTS and not args.force:
        sys.exit(f"Error: {len(hosts)} hosts is a lot. Use a smaller network or add --force.")

    print(f"Pinging {len(hosts)} hosts in {net} ...")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda h: is_alive(h, args.timeout), hosts))

    alive = [ip for ip, up in results if up]
    for ip in alive:
        print(f"  {ip} is up")
    print(f"{len(alive)} of {len(hosts)} hosts responded.")


if __name__ == "__main__":
    main()
