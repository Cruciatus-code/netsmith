<div align="center">

# Netsmith

### Small, sharp Python tools for network engineers

![Python](https://img.shields.io/badge/python-3.8%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Focus](https://img.shields.io/badge/focus-networking-0A66C2)

</div>

---

## What is this?

Netsmith is a growing toolbox of simple network scripts. Each tool is a single file with no third-party dependencies, so you can drop it on any machine with Python and use it straight away.

## Tools

| Tool | Folder | What it does |
|---|---|---|
| **Subnet calculator** | [`subnet-calculator/`](subnet-calculator) | Works out network, broadcast, mask, CIDR and host range for an IPv4 address |
| **Allowed VLAN updater** | [`vlan-tools/allowed_vlan_updater.py`](vlan-tools/allowed_vlan_updater.py) | Adds or removes VLANs on an existing trunk allowed-VLAN list and compresses the result into ranges |
| **IP in CIDR** | [`ip-tools/ip_in_cidr.py`](ip-tools/ip_in_cidr.py) | Checks which CIDR network(s) contain a given IP address |
| **CIDR splitter** | [`ip-tools/cidr_splitter.py`](ip-tools/cidr_splitter.py) | Splits a network into smaller subnets by prefix length or count |
| **Wildcard mask** | [`ip-tools/wildcard_mask.py`](ip-tools/wildcard_mask.py) | Converts a CIDR, mask or prefix length to a wildcard mask for ACLs and OSPF |
| **CIDR summarizer** | [`ip-tools/cidr_summarizer.py`](ip-tools/cidr_summarizer.py) | Collapses a list of networks into the smallest summary set |
| **Ping sweep** | [`scan-tools/ping_sweep.py`](scan-tools/ping_sweep.py) | Finds which hosts in a network respond to ping, in parallel |
| **Port check** | [`scan-tools/port_check.py`](scan-tools/port_check.py) | Checks which TCP ports are open on a host (a small nmap-style connect scan) |
| **DNS lookup** | [`dns-tools/dns_lookup.py`](dns-tools/dns_lookup.py) | Forward and reverse DNS lookups for names and IPs, one or many at once |

More tools are on the way.

## Quick start

```bash
git clone https://github.com/Cruciatus-code/netsmith.git
cd netsmith
python3 <folder>/<script>.py --help
```

## Subnet calculator

Two implementations of the same idea:

| Script | Approach | Input |
|---|---|---|
| [`subnet_cal.py`](subnet-calculator/subnet_cal.py) | Manual bitwise math, no libraries | Command line: `<ip/cidr>` or `<ip> <mask>` |
| [`subnet_calci.py`](subnet-calculator/subnet_calci.py) | Python's built-in `ipaddress` module | Edit the `ip_address` and `subnet_mask` values at the bottom of the file |

### Usage

```bash
git clone https://github.com/Cruciatus-code/netsmith.git
cd netsmith/subnet-calculator

python3 subnet_cal.py 192.168.0.100/24
python3 subnet_cal.py 10.1.2.3 255.255.0.0
python3 subnet_calci.py
```

### Example output

```
$ python3 subnet_cal.py 192.168.0.100/24
Address: 192.168.0.100
Mask: 255.255.255.0
Cidr: 24
Network: 192.168.0.0
Broadcast: 192.168.0.255
```

```
$ python3 subnet_calci.py
Subnet: 192.168.0.0
Subnet Mask: 255.255.255.0
Broadcast Address: 192.168.0.255
Number of Hosts: 254
First Host: 192.168.0.1
Last Host: 192.168.0.254
```

### Known limitations

- The subnet calculator scripts support IPv4 only.
- `subnet_cal.py` does not validate input.
- `subnet_calci.py` assumes at least a /30 network. Host counts for /31 and /32 are not handled.

## Usage examples

All scripts use only the Python standard library. Run any of them with `--help` for options. The subnet calculator examples are in the section above.

### Allowed VLAN updater

```
$ python3 vlan-tools/allowed_vlan_updater.py --current "1,10-20,30" --add "40-42,50"
Allowed VLANs: 1,10-20,30,40-42,50
Command: switchport trunk allowed vlan 1,10-20,30,40-42,50

$ python3 vlan-tools/allowed_vlan_updater.py --current "1,10-20,30" --add 25 --remove "15,30"
Allowed VLANs: 1,10-14,16-20,25
Command: switchport trunk allowed vlan 1,10-14,16-20,25
```

The command shown replaces the whole allowed list. Review it before applying it to a live trunk.

### IP in CIDR

```
$ python3 ip-tools/ip_in_cidr.py 10.5.5.5 10.0.0.0/8 192.168.0.0/16
10.5.5.5 in 10.0.0.0/8: True
10.5.5.5 in 192.168.0.0/16: False
```

The exit code is `0` if any network matches and `1` if none do, so it works in shell scripts.

### CIDR splitter

```
$ python3 ip-tools/cidr_splitter.py 192.168.0.0/24 --prefix 26
192.168.0.0/24 split into 4 x /26:
  192.168.0.0/26  (64 addresses)
  192.168.0.64/26  (64 addresses)
  192.168.0.128/26  (64 addresses)
  192.168.0.192/26  (64 addresses)
```

### Wildcard mask

```
$ python3 ip-tools/wildcard_mask.py 192.168.1.0/24
Prefix length: /24
Subnet mask:   255.255.255.0
Wildcard mask: 0.0.0.255
ACL entry:     192.168.1.0 0.0.0.255
```

### CIDR summarizer

```
$ python3 ip-tools/cidr_summarizer.py 192.168.0.0/24 192.168.1.0/24 192.168.2.0/24 192.168.3.0/24 10.0.0.0/8
5 networks summarized into 2:
  10.0.0.0/8
  192.168.0.0/22
```

### Ping sweep

```
$ python3 scan-tools/ping_sweep.py 192.168.1.0/28 --timeout 2
Pinging 14 hosts in 192.168.1.0/28 ...
  192.168.1.1 is up
  192.168.1.5 is up
2 of 14 hosts responded.
```

Options: `--timeout` (seconds per host), `--workers` (parallel pings), `--force` (allow more than 4096 hosts). It uses the system `ping` command, so it works on Linux, macOS and Windows. Some hosts block ping, so "no response" does not always mean "down".

### Port check

```
$ python3 scan-tools/port_check.py 192.168.1.1
Scanning 192.168.1.1 (192.168.1.1), 20 ports ...
PORT    STATE     SERVICE
22      open      ssh
80      open      http
443     open      https
3 open, 17 closed or filtered.

$ python3 scan-tools/port_check.py example.com -p 22,80,443
$ python3 scan-tools/port_check.py 10.0.0.5 -p 1-1024 --timeout 0.5
$ python3 scan-tools/port_check.py 10.0.0.5 -p 8000-8010,22 --show-closed
```

Without `-p` it checks 20 common ports. It does a plain TCP connect check, with no raw packets and no root needed. Only scan hosts you own or are authorized to test.

### DNS lookup

```
$ python3 dns-tools/dns_lookup.py example.com 8.8.8.8
example.com
  A     : 93.184.216.34
  AAAA  : 2606:2800:220:1:248:1893:25c8:1946
8.8.8.8
  PTR   : dns.google

$ python3 dns-tools/dns_lookup.py -f hosts.txt     # one name or IP per line
```

It uses your system resolver, so results match what your machine sees. The exit code is `1` if any lookup fails.

## Repo layout

```
netsmith/
├── subnet-calculator/
│   ├── subnet_cal.py
│   └── subnet_calci.py
├── vlan-tools/
│   └── allowed_vlan_updater.py
├── ip-tools/
│   ├── ip_in_cidr.py
│   ├── cidr_splitter.py
│   ├── wildcard_mask.py
│   └── cidr_summarizer.py
├── scan-tools/
│   ├── ping_sweep.py
│   └── port_check.py
├── dns-tools/
│   └── dns_lookup.py
├── .github/ISSUE_TEMPLATE/   # feedback / suggestion / question forms
└── README.md
```

## Feedback, suggestions and questions

Found a bug, have an idea, or want a new tool added? **[Open an issue](../../issues/new/choose)** and pick a template. Each one is labelled automatically so it's easy to triage:

| I want to... | Template | Label |
|---|---|---|
| Share feedback | Feedback | `feedback` |
| Suggest a feature or a new tool | Suggestion | `suggestion` |
| Ask a question | Question | `question` |

You can also add or change labels yourself from the sidebar of any issue.

---

<div align="center">

Made by **Lavisha**

</div>
