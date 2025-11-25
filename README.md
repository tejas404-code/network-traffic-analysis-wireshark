# 🛡️ Network Traffic Analysis Using Wireshark

A hands-on cybersecurity project focused on analyzing live network traffic to identify anomalies, insecure protocols, and early indicators of compromise within a simulated enterprise environment.

---

## 📌 Project Overview
This project demonstrates practical experience in network forensics and packet-level analysis. Using Wireshark, I captured and inspected real-time traffic to understand typical vs. anomalous behavior across key protocols such as TCP, DNS, ARP, HTTP, HTTPS, and ICMP.

---

## 🚀 Objectives
- Capture and analyze packet flows in a controlled lab environment  
- Identify suspicious activity, insecure communication, and protocol misuse  
- Understand how early attack indicators appear in packet captures  
- Strengthen practical skills in network security and monitoring  

---

## 🧰 Tools & Technologies
- **Wireshark**
- **Linux (Ubuntu / Kali)**
- **TCP/IP Suite**
- **VirtualBox / VMware** (for lab setup)
- **Python** (optional script-based analysis)

---

## 🔬 Key Tasks Performed
- Captured real-time packets from multiple network interfaces  
- Inspected TCP handshakes for retransmissions, resets, and malformed packets  
- Analyzed DNS queries for abnormal patterns and potential data exfiltration  
- Detected unencrypted HTTP sessions and flagged them as security risks  
- Identified ARP spoofing indicators by analyzing MAC/IP mismatches  
- Used Wireshark display filters such as:
  - `tcp.flags.syn==1`
  - `dns.qry.name`
  - `arp.duplicate-address-detected`
  - `http.request.method`

---

## 📊 Findings & Insights
Examples of insights that can be obtained from the captures:

- Plaintext HTTP traffic revealing sensitive request parameters  
- ARP table inconsistencies suggesting possible spoofing attempts  
- DNS queries with unusual frequency or destinations  
- Excessive TCP retransmissions indicating misconfigurations or instability  

---

## 🛠️ Mitigation Recommendations
- Enforce HTTPS-only configurations on web services  
- Implement Dynamic ARP Inspection (DAI) on switches  
- Enable DNS logging and anomaly detection alerts  
- Deploy IDS/IPS rules for ARP poisoning and suspicious DNS activity  
- Harden firewall rules to limit unnecessary broadcast and discovery traffic  

---

## 📁 Repository Structure

```text
📦 network-traffic-analysis
 ┣ 📂 captures
 ┃ ┣ sample-http.pcapng          (add your own)
 ┃ ┣ sample-arp-spoof.pcapng     (add your own)
 ┃ ┗ sample-dns-anomaly.pcapng   (add your own)
 ┣ 📂 reports
 ┃ ┗ analysis-report.md
 ┣ 📜 filters.txt
 ┣ 📜 capture_analysis.py
 ┣ 📜 README.md
```

You can replace the sample `.pcapng` filenames with your own captures.

---

## 🧪 Python Script (Optional)

The file `capture_analysis.py` provides a simple script to summarize packets from a `.pcap` or `.pcapng` file using `pyshark`.

---

## 🖼️ Suggested Screenshots

Add these as images in the repo (e.g., `images/` folder):

- Wireshark filter view for HTTP traffic  
- ARP spoofing or duplicate-address detection screenshot  
- DNS query list with suspicious domains  
- TCP stream analysis window  

---

## 📚 Learning Outcomes
- Gained practical experience with Wireshark for network forensics  
- Learned how to recognize abnormal patterns in network traffic  
- Improved understanding of protocol behavior (TCP, DNS, ARP, HTTP/HTTPS, ICMP)  
- Strengthened skills in documenting security findings and recommendations  

---

## 🔗 Author

**Tejas Hindlekar**  
Cybersecurity Student  
Wireshark • Network Security • SOC Fundamentals
