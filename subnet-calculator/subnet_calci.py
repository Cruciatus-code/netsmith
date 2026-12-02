import ipaddress

def calculate_subnet_details(ip_address, subnet_mask):
    network = ipaddress.IPv4Network(f"{ip_address}/{subnet_mask}", strict=False)

    subnet = str(network.network_address)
    subnet_mask = str(network.netmask)
    broadcast = str(network.broadcast_address)
    num_hosts = network.num_addresses - 2  # Excluding network and broadcast addresses
    first_host = str(network.network_address + 1)
    last_host = str(network.broadcast_address - 1)

    return subnet, subnet_mask, broadcast, num_hosts, first_host, last_host

# Example usage
ip_address = "192.168.0.100"
subnet_mask = "255.255.255.0"

subnet, subnet_mask, broadcast, num_hosts, first_host, last_host = calculate_subnet_details(ip_address, subnet_mask)

print("Subnet:", subnet)
print("Subnet Mask:", subnet_mask)
print("Broadcast Address:", broadcast)
print("Number of Hosts:", num_hosts)
print("First Host:", first_host)
print("Last Host:", last_host)
