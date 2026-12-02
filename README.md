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

More tools are on the way.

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

- IPv4 only.
- `subnet_cal.py` does not validate input.
- `subnet_calci.py` assumes at least a /30 network. Host counts for /31 and /32 are not handled.

## Repo layout

```
netsmith/
├── subnet-calculator/
│   ├── subnet_cal.py
│   └── subnet_calci.py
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
