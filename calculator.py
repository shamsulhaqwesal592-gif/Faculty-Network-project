import ipaddress


def calculate_vlsm(base_network, departments):

    network = ipaddress.IPv4Network(base_network)

    departments = sorted(
        departments,
        key=lambda item: item[1],
        reverse=True
    )

    current_ip = int(network.network_address)
    results = []

    for name, hosts in departments:

        if hosts < 1:
            raise ValueError("Hosts must be positive")

        size = 4

        # Reserve network, broadcast and gateway
        while size < hosts + 3:
            size *= 2

        prefix = 32 - (size.bit_length() - 1)

        subnet = ipaddress.IPv4Network(
            (current_ip, prefix)
        )

        if not subnet.subnet_of(network):
            raise ValueError("Not enough IP addresses")

        results.append({
            "Department": name,
            "Network": str(subnet.network_address),
            "Prefix": subnet.prefixlen,
            "Mask": str(subnet.netmask),
            "Gateway": str(subnet.network_address + 1),
            "First IP": str(subnet.network_address + 2),
            "Last IP": str(subnet.broadcast_address - 1),
            "Broadcast": str(subnet.broadcast_address),
            "Usable Hosts": subnet.num_addresses - 2
        })

        current_ip += size

    return results


if __name__ == "__main__":

    departments = [
        ("Students", 100),
        ("Labs", 50),
        ("Teachers", 25),
        ("Admin", 10),
        ("Servers", 10)
    ]

    results = calculate_vlsm(
        "192.168.10.0/24",
        departments
    )

    for result in results:
        print("\n-------------------------")

        for key, value in result.items():
            print(f"{key}: {value}")