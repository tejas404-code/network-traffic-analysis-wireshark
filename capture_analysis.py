#!/usr/bin/env python3

import argparse
from collections import Counter
import pyshark

def analyze_capture(file_path, limit=None):
    print(f"[+] Loading capture: {file_path}")
    capture = pyshark.FileCapture(file_path, only_summaries=True)

    protocol_counts = Counter()
    src_counts = Counter()
    dst_counts = Counter()

    packet_count = 0

    try:
        for pkt in capture:
            packet_count += 1
            protocol = getattr(pkt, "protocol", "UNKNOWN")
            src = getattr(pkt, "source", "UNKNOWN")
            dst = getattr(pkt, "destination", "UNKNOWN")

            protocol_counts[protocol] += 1
            src_counts[src] += 1
            dst_counts[dst] += 1

            if limit and packet_count >= limit:
                break
    finally:
        capture.close()

    print(f"\n[+] Total packets analyzed: {packet_count}\n")

    print("=== Top Protocols ===")
    for proto, count in protocol_counts.most_common(10):
        print(f"{proto:10} : {count}")

    print("\n=== Top Source IPs ===")
    for src, count in src_counts.most_common(10):
        print(f"{src:20} : {count}")

    print("\n=== Top Destination IPs ===")
    for dst, count in dst_counts.most_common(10):
        print(f"{dst:20} : {count}")


def main():
    parser = argparse.ArgumentParser(
        description="Simple network traffic summary using pyshark."
    )
    parser.add_argument(
        "pcap",
        help="Path to .pcap or .pcapng file"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Optional limit on number of packets to analyze"
    )

    args = parser.parse_args()
    analyze_capture(args.pcap, args.limit)


if __name__ == "__main__":
    main()
