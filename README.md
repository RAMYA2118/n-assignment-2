# Cryptographic Protocol Implementation & Threat Analysis

## 3. Security-Principle Mapping

* **RSA Principles Addressed**: **Confidentiality**, **Authentication**, and **Non-repudiation**. RSA asymmetric pairs support both public-key encryption (Confidentiality) and private-key digital signatures (Authentication & Non-repudiation).
* **Diffie-Hellman Principles Addressed**: **Confidentiality** (by enabling secure symmetric session key agreement over unencrypted mediums). It does **not** natively provide Authentication or Non-repudiation because basic Diffie-Hellman is unauthenticated and vulnerable to Man-in-the-Middle (MitM) attacks.
* **Key Exchange vs. Encryption Classification**: Diffie-Hellman is classified strictly as a *key exchange protocol* because it cannot encrypt or decrypt arbitrary plaintext messages; it produces a shared secret value ($K$). Conversely, RSA performs key generation, direct message encryption/decryption, and digital verification.

---

## 4. Threat-Model Write-up

### (a) Firewall Placement, Type, and Specific Filtering Rule
* **Placement**: Position a network firewall at the perimeter boundary (between public Internet router and the web DMZ) and host software firewalls on internal servers.
* **Type Recommendation**: A **Hybrid Approach** combining a **Hardware Next-Generation Firewall (NGFW)** at the edge with **Software Firewalls** (e.g., `iptables` / `ufw`) on individual server nodes.
* **Traffic-Filtering Rule**: 
  * `ALLOW TCP DST_PORT 443 FROM ANY TO Web_Server_DMZ_IP`
  * `DROP TCP DST_PORT 80 FROM ANY TO ALL` (or redirect HTTP 80 to HTTPS 443).

### (b) Host-based IDS vs. Network-based IDS Deployment
CampusConnect should deploy **both HIDS and NIDS**.
* **NIDS**: Detects network-wide port scans and volumetric flood attacks across segments, but cannot inspect encrypted payload traffic or detect local file system tampering on individual host servers.
* **HIDS**: Detects unauthorized local file modifications, privilege escalation, and suspicious process execution on individual servers, but cannot monitor unmonitored devices across network segments.

### (c) HTTP vs. HTTPS for Login Page & Specific Vulnerability
CampusConnect's login page **must use HTTPS**.
* **Specific Vulnerability Prevented**: **Credential Sniffing (Packet Eavesdropping)**.
* **Justification**: Plain HTTP transmits passwords unencrypted across network paths, allowing adversaries on local networks (e.g., Wi-Fi) to intercept plain credentials via packet capture tools. HTTPS encrypts session payloads via TLS.

### (d) Multi-Factor Authentication & Principle of Least Privilege
* **MFA Factors Required**:
  1. *Something You Know*: Password / Passphrase.
  2. *Something You Have*: TOTP authenticator code / hardware token.
* **Least Privilege Roles**:
  * **Student**: Read access to enrolled course materials, write access to personal assignments, read access to personal grades.
  * **Instructor**: Create/edit permissions for assigned courses, assignment publishing, and grading access for enrolled students.
  * **Admin**: Administrative platform management and user account provisioning; strictly restricted from altering academic grades or viewing private submission files.

### (e) Plausible Threat Scenario
* **Attack Scenario**: **ARP Spoofing Man-in-the-Middle Attack**.
* **Classification**: **Active Attack**.
* **Justification**: The adversary actively injects forged ARP response frames into the network to hijack routing tables, actively altering communication pathways between users and CampusConnect servers.
