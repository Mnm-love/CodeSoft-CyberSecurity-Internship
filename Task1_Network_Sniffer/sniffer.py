from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def packet_callback(packet):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = "OTHER"

        if packet.haslayer(TCP):
            protocol = "TCP"
        elif packet.haslayer(UDP):
            protocol = "UDP"
        elif packet.haslayer(ICMP):
            protocol = "ICMP"

        print(f"\n[+] Protocol: {protocol} | Source IP: {src_ip} --> Destination IP: {dst_ip}")

        if packet.haslayer(TCP) or packet.haslayer(UDP):
            print(f"    Ports: {packet.sport} --> {packet.dport}")

        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"    Payload: {payload.decode('utf-8', errors='ignore')[:100]}")

print("Starting Network Sniffer... Press Ctrl+C to stop.")
sniff(prn=packet_callback, count=20, store=False)
