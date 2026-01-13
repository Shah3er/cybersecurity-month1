"""
Basic Network Sniffer
Educational use only.

What it does:
- Captures a limited number of packets
- Prints protocol, source IP, destination IP, and ports (if applicable)

Requirements:
- Python 3.x
- scapy
- Run with admin/root privileges
"""

from scapy.all import sniff, IP, TCP, UDP

def process_packet(packet):
    # Check if the packet has an IP layer
    if IP in packet:
        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        protocol = ip_layer.proto

        # Default values
        src_port = "-"
        dst_port = "-"

        # Check for TCP
        if TCP in packet:
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            protocol_name = "TCP"

        # Check for UDP
        elif UDP in packet:
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
            protocol_name = "UDP"

        else:
            protocol_name = "Other"

        print(f"Protocol: {protocol_name} | "
              f"Source: {src_ip}:{src_port} | "
              f"Destination: {dst_ip}:{dst_port}")

if __name__ == "__main__":
    print("Starting basic network sniffer...")
    print("Press Ctrl+C to stop.\n")

    # Capture only 20 packets for safety
    sniff(prn=process_packet, count=20, store=False)
