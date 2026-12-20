import os
import time
from scapy.all import sniff, sendp, Ether, IPv6, ICMPv6ND_RA, ICMPv6NDOptRDNSS

IFACE = os.getenv("IFACE", "enp0s31f6")
ROUTER_LL = os.getenv("ROUTER_LL", "fe80::1")

def send_revoke():
    pkt = (
        Ether(dst="33:33:00:00:00:01") /
        IPv6(src=ROUTER_LL, dst="ff02::1", hlim=255) /
        ICMPv6ND_RA(routerlifetime=0) /
        ICMPv6NDOptRDNSS(lifetime=0, dns=[ROUTER_LL])
    )
    sendp(pkt, iface=IFACE, verbose=False)

def handle_pkt(pkt):
    if pkt.haslayer(IPv6) and pkt[IPv6].src == ROUTER_LL and pkt.haslayer(ICMPv6NDOptRDNSS):
        if pkt[ICMPv6NDOptRDNSS].lifetime > 0:
            print(f"[{time.strftime('%H:%M:%S')}] Caught RDNSS from {ROUTER_LL} on {IFACE}, revoking!", flush=True)
            time.sleep(0.05)
            send_revoke()

print(f"Listening silently on {IFACE} for {ROUTER_LL} RAs...", flush=True)
send_revoke()
sniff(
    iface=IFACE,
    lfilter=lambda p: p.haslayer(ICMPv6ND_RA),
    prn=handle_pkt,
    store=0
)
