"""Synthetic industrial telemetry and rule-based defensive detection."""
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import random

DEVICES = ("Motor-01", "Robot-01", "Conveyor-01", "PLC-01")
SCENARIOS = ("Normal", "Overheating", "Suspicious logins", "Network anomaly", "Overspeed", "Mixed incident")

@dataclass(frozen=True)
class Reading:
    device: str
    temperature: float
    rpm: int
    failed_logins: int
    traffic: float
    origin: str = "simulation"

    def __post_init__(self):
        if self.device not in DEVICES:
            raise ValueError("Unknown device")
        if not (0 <= self.temperature <= 150 and 0 <= self.rpm <= 5000
                and 0 <= self.failed_logins <= 100 and 0 <= self.traffic <= 2000):
            raise ValueError("Reading outside simulation range")

def analyze(r: Reading) -> dict:
    alerts = []
    def add(condition, category, severity, message):
        if condition:
            alerts.append({"category": category, "severity": severity, "message": message})
    add(r.temperature >= 80, "Operational", "critical" if r.temperature >= 100 else "warning", "High temperature")
    add(r.rpm > 3000, "Operational", "warning", "Overspeed")
    add(r.failed_logins >= 5, "Security", "critical" if r.failed_logins >= 10 else "warning", "Repeated failed logins")
    add(r.traffic >= 800, "Security", "warning", "Unusual network traffic")
    status = "critical" if any(a["severity"] == "critical" for a in alerts) else "warning" if alerts else "normal"
    return {**asdict(r), "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "status": status, "alerts": alerts}

def simulate(device: str, scenario: str, rng=None) -> Reading:
    if scenario not in SCENARIOS:
        raise ValueError("Unknown scenario")
    rng = rng or random.Random()
    temp, rpm, logins, traffic = round(rng.uniform(40, 72), 1), rng.randint(900, 2200), rng.randint(0, 2), round(rng.uniform(70, 300), 1)
    if scenario in ("Overheating", "Mixed incident"):
        temp = round(rng.uniform(85, 115), 1)
    if scenario in ("Suspicious logins", "Mixed incident"):
        logins = rng.randint(6, 18)
    if scenario in ("Network anomaly", "Mixed incident"):
        traffic = round(rng.uniform(850, 1300), 1)
    if scenario == "Overspeed":
        rpm = rng.randint(3100, 4200)
    return Reading(device, temp, rpm, logins, traffic)
