# ra-poison (IPv6 RDNSS Revoker)

[Docker Hub](https://docker.com<your-dockerhub-username>/ra-poison)

A lightweight (~63 MB RAM), offline-ready Alpine Linux container that neutralizes unwanted IPv6 DNS advertisements (`RDNSS`) from locked ISP routers on local networks.

## Why Use This?
Many ISP-locked home gateways continue broadcasting themselves (e.g., `fe80::1`) as the primary IPv6 DNS server via ICMPv6 Router Advertisements (RA) even when DHCP is disabled and there is no WAN IPv6 connectivity. Mobile devices (especially Android) prioritize this IPv6 DNS server and receive `NXDOMAIN` responses for local domains, completely bypassing custom local DNS servers like AdGuard Home or Pi-hole.

`ra-poison` silently listens for Router Advertisements containing `RDNSS` options from your ISP router and immediately broadcasts a matching ICMPv6 RA packet with `RDNSS lifetime = 0`, instructing local clients to drop the router's DNS entry and use your local DHCP/DNS server instead.

## Features
* **Silent & Reactive:** Uses zero continuous packet flooding—only sends a single revocation packet when the router advertises `RDNSS`.
* **100% Offline-Ready:** All Python and `scapy` dependencies are pre-baked into the image so it starts instantly without internet access.
* **Lightweight:** Uses ~63 MB of RAM and negligible CPU.
* **Configurable:** Customize the network interface and target router link-local IP via environment variables.

## Docker Compose / TrueNAS Custom App YAML

> **Note:** Requires `network_mode: host` and `NET_ADMIN` / `NET_RAW` capabilities to sniff and send Layer 2 ICMPv6 Neighbor Discovery packets on your LAN.

~~yaml
services:
  ra-poison:
    image: <dockerhub-username>/ra-poison:latest
    pull_policy: if_not_present
    container_name: ra-poison
    network_mode: host
    restart: unless-stopped
    environment:
      - IFACE=enp0s31f6
      - ROUTER_LL=fe80::1
    cap_add:
      - NET_ADMIN
      - NET_RAW
~~

## Environment Variables

| Variable | Default | Description |
| :--- | :--- | :--- |
| `IFACE` | `enp0s31f6` | Host network interface connected to your LAN |
| `ROUTER_LL` | `fe80::1` | Link-local IPv6 address of the ISP router advertising `RDNSS` |

## Disclaimer
Intended strictly for managing your own local home network when ISP-locked hardware prevents disabling IPv6 Router Advertisements.
