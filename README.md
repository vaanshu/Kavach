# Project Kavach – Cybersecurity Assessment

## Overview

Project Kavach is a comprehensive cybersecurity assessment conducted across three workstreams:

* **Part A – Network Forensics & Incident Investigation**
* **Part B – Web Application Security Assessment**
* **Part C – Threat Modeling & Security Architecture Recommendations**

The objective was to investigate a suspected compromise, identify web application vulnerabilities, develop remediation strategies, and propose defense-in-depth improvements for a fictional financial services organization, **Meridian FinServe Pvt. Ltd.**

---

# Repository Structure

```
Kavach/
│
├── Part-A_Network Forensics/
│   ├── Report - A.pdf
│   ├── Triage-Notes.pdf
│   ├── Hypothesis.pdf
│   ├── Architecture Proposal.pdf
│   └── ioc.csv
│
├── Part-B_WebApp_Assessment/
│   ├── DVWA/
│   ├── JuiceShop/
│   ├── SAST/
│   └── Report - B.pdf
│
├── Part-C_Synthesis/
│   ├── STRIDE Model.pdf
│   ├── Defence-in-Depth Proposal.pdf
│   └── Exec Readout.pdf
│
├── Reflection.pdf
└── prompt logs.pdf
```

---

# Part A – Network Forensics

## Objective

Investigate a packet capture (PCAP) to determine whether a compromise occurred and reconstruct the attack chain.

## Key Findings

* Host **10.1.17.215** communicated with external IP **5.252.153.241**
* Multiple PowerShell scripts were downloaded
* Scripts established persistent command-and-control communication
* Additional payloads including **TeamViewer.exe** and **TV.dll** were retrieved
* VirusTotal analysis identified PowerShell scripts and DLL payloads as malicious

## Deliverables

* Traffic inventory
* Indicators of Compromise (IOC)
* Hypothesis validation
* Malware communication analysis
* Architecture improvement proposal

---

# Part B – Web Application Security Assessment

## Test Environment

Applications deployed locally using Docker:

### DVWA

Damn Vulnerable Web Application (DVWA)

### OWASP Juice Shop

Modern intentionally vulnerable web application used for security training.

---

## Vulnerabilities Demonstrated

### OWASP A01 – Broken Access Control

* IDOR (Insecure Direct Object Reference)

### OWASP A03 – Injection

* SQL Injection
* Reflected Cross-Site Scripting (XSS)
* Stored Cross-Site Scripting (XSS)
* Command Injection
* Local File Inclusion (LFI)

### OWASP A07 – Identification & Authentication Failures

* Weak authentication and account security controls

---

## Static Application Security Testing (SAST)

Tool Used:

* Semgrep Community Edition

Activities:

* Baseline scan
* Vulnerability introduction
* Detection validation
* Code remediation
* Post-fix verification

Results:

* Vulnerable implementation detected successfully
* Remediated code produced zero findings

---

# Part C – Security Synthesis

## Threat Modeling

A STRIDE-based threat model was developed to correlate findings across both the network and application layers.

### Cross-Surface Threat Chains

1. Malware Infection → Credential Theft → Web Portal Abuse
2. Web Application Exploitation → Data Exfiltration → Network-Level Indicators

---

## Defense-in-Depth Strategy

Recommendations were provided across:

* Identity
* Perimeter
* Segmentation
* Application Security
* Data Protection
* Observability
* Incident Response

Each recommendation includes implementation effort estimates and operational trade-offs.

---

# Executive Summary

The assessment demonstrated how weaknesses in network security and web application security can combine to increase organizational risk.

Primary risks identified:

* Malware-based remote access
* Customer data exposure
* Injection vulnerabilities
* Weak authentication controls
* Lack of centralized monitoring and detection

The proposed controls significantly reduce attack surface while improving visibility, containment, and response capabilities.

---

# Tools Used

* Wireshark
* VirusTotal
* Docker Desktop
* DVWA
* OWASP Juice Shop
* Semgrep CE
* PowerShell
* GitHub

---

# Authors

404-Not Found

Prepared as part of a cybersecurity assessment and secure systems analysis exercise.
