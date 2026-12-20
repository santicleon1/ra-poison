FROM python:3.12-alpine

RUN apk add --no-cache libpcap tcpdump && \
    pip install --no-cache-dir scapy

COPY kill_fe80_dns.py /kill_fe80_dns.py

CMD ["python3", "/kill_fe80_dns.py"]
