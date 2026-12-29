<p align="center"><img src="https://raw.githubusercontent.com/mahmud-ibrahim-tech/mahmud-ibrahim-tech/main/docs/logo.webp" alt="Mahmud Ibrahim" width="72"></p>

# Industrial Cyber-Physical Security

**Wie lassen sich auffällige industrielle Messdaten nachvollziehbar als Sicherheitsereignisse einordnen?**

Eine defensive Lernsimulation mit synthetischer Telemetrie, regelbasierter Erkennung und einem Dashboard; keine echten Netzwerkangriffe.

[**Interaktive Demo öffnen**](https://mahmud-industrial-security.streamlit.app/) · [Tests & GitHub Actions](https://github.com/mahmud-ibrahim-tech/industrial-cyber-physical-security/actions) · [Technikportfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)

## Einblick in die Live-Demo

![Screenshot der tatsächlichen Lernsimulation](docs/preview.webp)

*Aufnahme der laufenden Lernanwendung im Dezember 2026, vor Aktualisierung des Logos. Alle Werte sind simuliert.*

[![Automatisierte Tests](https://github.com/mahmud-ibrahim-tech/industrial-cyber-physical-security/actions/workflows/tests.yml/badge.svg)](https://github.com/mahmud-ibrahim-tech/industrial-cyber-physical-security/actions/workflows/tests.yml)

## So funktioniert das Modell

```mermaid
flowchart LR
  A["Synthetische Telemetrie"] --> B["Validierung und Erkennungsregeln"]
  B --> C["Sitzungsbezogene Ereignisse"]
  C --> D["Dashboard und Filter"]
  D --> E["CSV-Export"]
  F["Separate lokale SQLite-Datenbank"] --> G["Lokale REST-API"]
```

*Vereinfachtes Funktionsmodell, keine industrielle Schaltungs- oder Sicherheitsdokumentation.*

## Selbst ausprobieren

Ein Gerät und ein Szenario auswählen, Ereignisse erzeugen, die Warnstufe prüfen und einen Bericht als CSV exportieren. Danach Normalzustand und Auffälligkeit miteinander vergleichen.

**Fragen zum Weiterlernen:** Warum kann eine Schwellenwertregel Fehlalarme auslösen? Wie unterscheidet sich synthetische Telemetrie von Daten einer realen Anlage?

---

## Technische Dokumentation

Educational portfolio project by Mahmud Ibrahim.
Synthetic industrial device telemetry and defensive event analysis. No real network scanning, machine control, production security or safety certification.

## Local setup (Windows CMD)
In the project directory, after activating the virtual environment:
```
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Select a device and scenario, generate events, inspect alerts, filter device history, and export a CSV report. Dashboard events are isolated per Streamlit session, limited to 1,000 records, and are not persistent after the session ends. Clearing history affects only that session. The optional local API uses a separate SQLite store and does not expose dashboard session events.

## Tests
```
python -m unittest discover -s tests -v
```

## Optional local REST API
In a second terminal:
```
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. The demo API has no authentication; keep it local.

## Docker
```
docker build -t industrial-security .
docker run --rm -p 127.0.0.1:8501:8501 -v industrial-data:/app/data industrial-security
```
GitHub Actions runs tests on push and pull request. The latest verified GitHub Actions run passed 14 automated tests; Docker deployment has not been independently verified.

## Design
- engine.py: validated synthetic telemetry and illustrative threshold-based detection.
- storage.py: SQLite event persistence for the separate local API.
- main.py: Streamlit dashboard, charts, simulation controls, isolated session history and CSV export.
- api.py: local read-only REST interface.
- tests/: automated core logic and persistence tests.

Machine learning is a future extension. Do not expose the unauthenticated local API to the public internet.

## Online demo
[Open the educational Streamlit dashboard](https://mahmud-industrial-security.streamlit.app/) — public simulation only; the unauthenticated local API is not part of this demo. The free app may sleep after inactivity.

[LinkedIn project announcement](https://www.linkedin.com/feed/update/urn:li:activity:7542735803865673729/)

## Mahmud Ibrahim — Engineering Portfolio

[Interactive Mahmud Ibrahim portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/) · [LinkedIn](https://www.linkedin.com/in/mahmud-ibrahim-tech/)

Explore all five independent learning simulations and interactive challenges in one place.

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)


## Herkunft, Rechte und Datenschutz

[Quellen- und Rechtehinweise](SOURCE_PROVENANCE.md) · [Drittanbieter-Lizenzen](THIRD_PARTY_NOTICES.md) · [Nutzungs- und Datenschutzhinweise](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html). Lernprojekt mit KI-Unterstützung; keine industrielle Zertifizierung oder geschäftliche Zugehörigkeit.
