# CodeSoft Cyber Security Internship

Completed tasks for the **CodeSoft Cyber Security Internship**:

* **Task 1 (`Task1_Network_Sniffer`):** Python & Scapy live network packet sniffer capturing IP, TCP, UDP, and ICMP traffic.
* **Task 2 (`Task2_Phishing_Awareness`):** Interactive multi-topic Phishing & Social Engineering training course with animations, simulated vishing voice logs, and a scored exam.
* **Task 3 (`Task3_Secure_Coding_Review`):** Static security code review using Bandit and OWASP remediation in Python.
* **Task 4 (`Task4_Network_IDS`):** Real-time Python & Scapy Network Intrusion Detection System (NIDS) with custom signature rules, automated response logging, and a live HTML attack dashboard.

## Launch Task 2

The interactive course will be available at [this GitHub Pages link](https://mnm-love.github.io/CodeSoft-CyberSecurity-Internship/Task2_Phishing_Awareness/) after Pages is enabled and the deployment workflow succeeds. To enable it, a repository administrator must go to **Settings → Pages** and set **Build and deployment → Source** to **GitHub Actions**. Then run the **Deploy static site to GitHub Pages** workflow in the Actions tab.

GitHub's file preview does not run HTML interactively. To run the course locally, clone this repository, then run:

```bash
cd Task2_Phishing_Awareness
python3 -m http.server 8000
```

Open `http://localhost:8000/` in your browser.
