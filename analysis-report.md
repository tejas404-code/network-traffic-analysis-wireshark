# Network Traffic Analysis Report

## 1. Overview
This report summarizes the analysis of network traffic captured from a simulated enterprise environment using Wireshark.

## 2. Environment
- OS: Ubuntu / Kali Linux
- Tools: Wireshark, pyshark (Python)
- Network: Virtual lab environment with multiple hosts

## 3. Methodology
1. Captured live traffic using Wireshark on the primary interface.
2. Applied display filters to isolate:
   - TCP handshakes and retransmissions
   - DNS queries and responses
   - ARP requests and replies
   - HTTP requests and responses
3. Exported capture files (`.pcapng`) for offline analysis.
4. Used a Python script (`capture_analysis.py`) to summarize protocols and IP activity.

## 4. Key Findings
- **Plaintext HTTP Traffic**
  - Observed HTTP requests containing query parameters sent in cleartext.
  - Risk: Sensitive data could be intercepted by an attacker on the same network.

- **ARP Anomalies**
  - Detected duplicate ARP replies for the same IP address.
  - Risk: Possible ARP spoofing attempt, enabling man-in-the-middle attacks.

- **DNS Behavior**
  - Identified repeated DNS queries to a small set of external domains.
  - Risk: Could indicate beaconing or misconfigured software.

## 5. Recommendations
- Enforce HTTPS on all internal and external web services.
- Enable Dynamic ARP Inspection (DAI) and port security on switches.
- Monitor DNS logs and configure alerts for unusual query patterns.
- Deploy IDS/IPS rules for ARP spoofing and suspicious DNS activity.

## 6. Conclusion
The analysis highlights how packet-level inspection can reveal misconfigurations and potential attack indicators that are not visible at higher layers. Regular network traffic analysis using tools like Wireshark is essential for maintaining a strong security posture.
