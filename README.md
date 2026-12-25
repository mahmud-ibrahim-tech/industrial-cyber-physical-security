# Industrial Cyber-Physical Security

Educational learning project by Mahmud Ibrahim, built with AI-assisted learning.
Synthetic industrial device telemetry and defensive event analysis. No real network scanning, machine control, production security or safety certification.

## Local setup (Windows CMD)
In the project directory, after activating the virtual environment:
```
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Select a device and scenario, generate events, inspect alerts, filter device history, and export a CSV report. SQLite persists events locally; deleting history deletes all simulation records.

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
GitHub Actions runs tests on push and pull request. Build and CI need to be verified in the target environment.

## Design
- engine.py: validated synthetic telemetry and illustrative threshold-based detection.
- storage.py: SQLite event persistence.
- main.py: Streamlit dashboard, charts, simulation controls and CSV export.
- api.py: local read-only REST interface.
- tests/: automated core logic and persistence tests.

Cloud deployment and machine learning are future extensions, not implemented. Do not expose this unauthenticated demo to the public internet as a security product.

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)
