import json
import datetime
from scapy.all import sniff, IP, TCP, ICMP, Raw

with open("ids_rules.json", "r") as f:
    RULES = json.load(f)["rules"]

alerts_history = []
blocked_ips = set()

def trigger_response(rule, src_ip, dst_ip, details):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert_msg = f"[{timestamp}] [SID:{rule['sid']}] [{rule['severity']}] {rule['name']} | {src_ip} -> {dst_ip} ({details})"
    print(f"\n🚨 ALERT: {alert_msg}")

    if "BLOCK_IP" in rule["action"] or "QUARANTINE" in rule["action"]:
        if src_ip not in blocked_ips:
            blocked_ips.add(src_ip)
            print(f"🛡️ RESPONSE TRIGGERED: Source IP {src_ip} added to Automated Blocklist!")

    with open("alerts.log", "a", encoding="utf-8") as log:
        log.write(alert_msg + "\n")

    alerts_history.append({
        "time": timestamp,
        "sid": rule["sid"],
        "name": rule["name"],
        "severity": rule["severity"],
        "src": src_ip,
        "dst": dst_ip
    })
    generate_dashboard()

def generate_dashboard():
    counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0, "CRITICAL": 0}
    rows = ""
    for a in reversed(alerts_history[-15:]):
        counts[a["severity"]] += 1
        rows += f"<tr><td>{a['time']}</td><td>{a['sid']}</td><td><b>{a['severity']}</b></td><td>{a['name']}</td><td>{a['src']} &rarr; {a['dst']}</td></tr>"

    html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><meta http-equiv="refresh" content="5">
<title>NIDS Live Attack Dashboard</title>
<style>
  body {{ font-family: Arial, sans-serif; background: #0b1120; color: #f8fafc; padding: 25px; }}
  .wrap {{ max-width: 950px; margin: auto; }}
  h1 {{ color: #38bdf8; }}
  .cards {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 20px; }}
  .card {{ background: #1e293b; padding: 18px; border-radius: 10px; text-align: center; border-top: 4px solid #38bdf8; }}
  .card h2 {{ margin: 5px 0; font-size: 2rem; }}
  table {{ width: 100%; border-collapse: collapse; background: #1e293b; border-radius: 8px; overflow: hidden; }}
  th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #334155; }}
  th {{ background: #0f172a; color: #38bdf8; }}
</style></head><body><div class="wrap">
  <h1>🛡️ Network Intrusion Detection System (NIDS) — Live Dashboard</h1>
  <p>Auto-refreshes every 5 seconds | Blocked IPs: <b>{len(blocked_ips)}</b></p>
  <div class="cards">
    <div class="card"><span>LOW</span><h2>{counts['LOW']}</h2></div>
    <div class="card" style="border-color:#facc15;"><span>MEDIUM</span><h2>{counts['MEDIUM']}</h2></div>
    <div class="card" style="border-color:#fb923c;"><span>HIGH</span><h2>{counts['HIGH']}</h2></div>
    <div class="card" style="border-color:#ef4444;"><span>CRITICAL</span><h2>{counts['CRITICAL']}</h2></div>
  </div>
  <table><tr><th>Timestamp</th><th>Rule SID</th><th>Severity</th><th>Signature</th><th>Traffic Flow</th></tr>{rows}</table>
</div></body></html>"""
    with open("dashboard.html", "w", encoding="utf-8") as f:
        f.write(html)

def inspect_packet(pkt):
    if not pkt.haslayer(IP):
        return
    src, dst = pkt[IP].src, pkt[IP].dst

    if pkt.haslayer(ICMP):
        trigger_response(RULES[0], src, dst, "ICMP Echo Request/Reply")

    if pkt.haslayer(TCP):
        dport = pkt[TCP].dport
        for rule in RULES:
            if rule["protocol"] == "TCP" and "ports" in rule and dport in rule["ports"]:
                trigger_response(rule, src, dst, f"Target Port {dport}")
        if pkt.haslayer(Raw):
            payload = pkt[Raw].load.decode("utf-8", errors="ignore").upper()
            for kw in RULES[3]["keywords"]:
                if kw in payload:
                    trigger_response(RULES[3], src, dst, f"Matched Signature: {kw}")

print("🛡️ Starting NIDS Engine... Monitoring live traffic (Press Ctrl+C to stop).")
generate_dashboard()
sniff(prn=inspect_packet, store=False)
