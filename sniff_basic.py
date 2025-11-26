from scapy.all import IP, ICMP, sr1
import time  # <-- needed for sleep

target = "127.0.0.1"
print(f"Sending ICMP ping to {target}...")

for i in range(1, 6):
    print(f"\nSending ICMP ping #{i} to {target}....") 
    resp = sr1(IP(dst=target)/ICMP(), timeout=3, verbose=False)

    if resp:
        print("Response received:")
        print(resp.summary())
        resp.show()
    else:
        print("No response")

    time.sleep(1)
