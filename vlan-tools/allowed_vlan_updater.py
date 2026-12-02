#!/usr/bin/env python3
"""Add (or remove) VLANs on an existing trunk allowed-VLAN list.

Usage:
    ./allowed_vlan_updater.py --current "1,10-20,30" --add "40-42,50"
    ./allowed_vlan_updater.py --current "1,10-20,30" --remove "15,30"
    ./allowed_vlan_updater.py --current "1,10-20" --add 25 --remove 12

Prints the merged list (ranges compressed) and the matching Cisco-style command.
"""
import argparse
import sys

MIN_VLAN, MAX_VLAN = 1, 4094


def parse_vlans(text):
    """Turn '1,10-12,20' into {1, 10, 11, 12, 20}."""
    vlans = set()
    for part in text.replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            start, end = (int(x) for x in part.split("-", 1))
            if start > end:
                raise ValueError(f"Invalid range '{part}': start is greater than end")
            vlans.update(range(start, end + 1))
        else:
            vlans.add(int(part))
    bad = [v for v in vlans if not MIN_VLAN <= v <= MAX_VLAN]
    if bad:
        raise ValueError(f"VLAN IDs must be {MIN_VLAN}-{MAX_VLAN}, got: {sorted(bad)}")
    return vlans


def compress_vlans(vlans):
    """Turn {1, 10, 11, 12, 20} into '1,10-12,20'."""
    ordered = sorted(vlans)
    ranges = []
    start = prev = None
    for vlan in ordered:
        if start is None:
            start = prev = vlan
        elif vlan == prev + 1:
            prev = vlan
        else:
            ranges.append((start, prev))
            start = prev = vlan
    if start is not None:
        ranges.append((start, prev))
    return ",".join(str(a) if a == b else f"{a}-{b}" for a, b in ranges)


def main():
    parser = argparse.ArgumentParser(description="Update a trunk allowed-VLAN list.")
    parser.add_argument("--current", required=True, help='existing list, e.g. "1,10-20,30"')
    parser.add_argument("--add", default="", help="VLANs to add")
    parser.add_argument("--remove", default="", help="VLANs to remove")
    args = parser.parse_args()

    try:
        vlans = parse_vlans(args.current)
        vlans |= parse_vlans(args.add)
        vlans -= parse_vlans(args.remove)
    except ValueError as err:
        sys.exit(f"Error: {err}")

    result = compress_vlans(vlans)
    print(f"Allowed VLANs: {result if result else '(none)'}")
    print(f"Command: switchport trunk allowed vlan {result if result else 'none'}")


if __name__ == "__main__":
    main()
