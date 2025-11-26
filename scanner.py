#!/usr/bin/env python3
from scapy.all import *

# 1. Create the ARP request packet to scan the network
arp_requests = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst="192.168.50.1/24")

# 2. Send the packet and receive responses
# We use srp() which stands for "Send and Receive Packets"
answered_list, unanswered_list = srp(arp_requests, timeout=3, verbose=False)

# 3. Print the results in a clean table
print("IP Address\t\tMAC Address")
print("-----------------------------------------")
for request, answer in answered_list:
    print(answer.psrc, "\t\t", answer.hwsrc)
