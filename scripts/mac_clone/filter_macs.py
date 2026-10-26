from collections import defaultdict

def get_live_devices(file_path="netdiscover_result.txt"):
    """
    Parses a netdiscover output file and filters out MAC addresses
    that appear on multiple distinct IPs (ghost/bot profiles).
    
    Returns:
        list: A list of dictionaries containing 'ip', 'mac', and 'vendor'
    """
    mac_to_ips = defaultdict(list)
    parsed_entries = []

    try:
        with open(file_path, "r") as f:
            for line in f:
                # Skip empty lines or header rows
                if not line.strip() or "MAC Address" in line or "IP Address" in line:
                    continue

                parts = line.split(maxsplit=4)
                if len(parts) >= 5:
                    ip, mac, count, size, vendor = parts
                    mac = mac.lower().strip()

                    mac_to_ips[mac].append(ip)
                    parsed_entries.append({
                        "ip": ip,
                        "mac": mac,
                        "vendor": vendor.strip()
                    })
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return []

    # Filter out MACs appearing on multiple distinct IPs
    live_devices = [
        entry for entry in parsed_entries 
        if len(set(mac_to_ips[entry["mac"]])) < 2
    ]

    return live_devices

# =====================================================================
# HOW TO PLUG INTO YOUR MAIN SCRIPT:
# =====================================================================
if __name__ == "__main__":
    # Call the function
    targets = get_live_devices("netdiscover_result.txt")
    
    # Loop over the clean live devices in your pipeline
    print(f"[+] Found {len(targets)} valid targets for MAC operations:")
    for target in targets:
        print(f" -> Target: {target['ip']} | MAC: {target['mac']} | Vendor: {target['vendor']}")
