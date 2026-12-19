# Task 1: Basic Network Sniffer

A Python packet sniffer built with [Scapy](https://scapy.net/) that captures network packets and prints a short summary of their protocol and addressing.

## What It Shows

- IPv4 source and destination addresses
- TCP, UDP, ICMP, or other protocol classification
- Source and destination ports for TCP/UDP packets
- Up to 100 characters of printable payload text

The script captures 20 packets and then exits.

## Run

```bash
python3 -m pip install scapy
sudo python3 sniffer.py
```

Packet capture normally requires administrator privileges. The available interfaces and packet types can vary by operating system.

## Stop

Press `Ctrl+C` to stop before all 20 packets are captured.

## Authorization Notice

Capture traffic only on networks and devices you own or have explicit permission to monitor.
