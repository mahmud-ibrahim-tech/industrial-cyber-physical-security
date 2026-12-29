import pandas as pd
import streamlit as st
from engine import DEVICES, SCENARIOS, Reading, analyze, simulate
from copy import deepcopy

# Isolate public demo data per browser session; the local API retains its own SQLite store.
def save(event):
    events = st.session_state.setdefault('simulation_events', [])
    events.append({'id': st.session_state.get('next_event_id', 1), **deepcopy(event)})
    st.session_state['next_event_id'] = events[-1]['id'] + 1
    del events[:-1000]

def list_events():
    return deepcopy(st.session_state.get('simulation_events', []))

def reset():
    st.session_state['simulation_events'] = []
    st.session_state['next_event_id'] = 1

st.set_page_config(page_title="Industrial CPS Security", page_icon="🛡️", layout="wide")

# Shared Mahmud Ibrahim identity; the simulation stays independent.
from pathlib import Path
st.sidebar.image(str(Path(__file__).with_name("mi-lab-logo.webp")), width=100)
st.sidebar.caption("Mahmud Ibrahim · Lernstation 05")
st.sidebar.markdown("[← Mahmud Ibrahim · Portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)")
with st.sidebar.expander("Weitere Stationen / Other stations"):
    st.markdown("[Robotics](https://mahmud-robotic-arm.streamlit.app/)\n\n[Automation](https://mahmud-industrial-automation.streamlit.app/)\n\n[Monitoring](https://mahmud-smart-factory.streamlit.app/)\n\n[Traffic](https://mahmud-smart-traffic.streamlit.app/)\n\n**Cybersecurity · aktuell / current**")
st.sidebar.markdown("[Datenschutz und Nutzung](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html)")
st.sidebar.divider()

st.title("Industrial Cyber-Physical Security")
st.caption("Mahmud Ibrahim · Educational simulation · No connection to real machinery or networks")
st.sidebar.header("Simulation controls")
device = st.sidebar.selectbox("Device", DEVICES)
scenario = st.sidebar.selectbox("Scenario", SCENARIOS)
if st.sidebar.button("Simulate event", use_container_width=True):
    save(analyze(simulate(device, scenario)))
if st.sidebar.button("Generate 20 events", use_container_width=True):
    for _ in range(20):
        save(analyze(simulate(device, scenario)))
with st.sidebar.expander("Manual reading"):
    with st.form("manual"):
        temp = st.slider("Temperature (°C)", 0.0, 150.0, 65.5)
        rpm = st.slider("Speed (RPM)", 0, 5000, 1500)
        logins = st.slider("Failed logins", 0, 100, 0)
        traffic = st.slider("Traffic (Mbps)", 0, 2000, 150)
        if st.form_submit_button("Record reading"):
            save(analyze(Reading(device, temp, rpm, logins, traffic)))
events = list_events()
if not events:
    st.info("Generate a scenario or record a manual reading to start.")
    st.stop()
df = pd.DataFrame(events)
selected = st.multiselect("Filter devices", DEVICES, default=list(DEVICES))
filtered = df[df.device.isin(selected)].copy()
if filtered.empty:
    st.info("No events for selected devices.")
    st.stop()
overview, incident_tab, history, architecture = st.tabs(["Overview", "Incidents", "Event log", "System design"])
with overview:
    a,b,c,d = st.columns(4)
    a.metric("Recorded events", len(filtered))
    b.metric("Normal", int((filtered.status == "normal").sum()))
    c.metric("Warnings", int((filtered.status == "warning").sum()))
    d.metric("Critical", int((filtered.status == "critical").sum()))
    st.subheader("Latest device readings")
    latest = filtered.groupby("device").tail(1)
    st.dataframe(latest[["device","status","temperature","rpm","failed_logins","traffic"]], use_container_width=True, hide_index=True)
    st.subheader("Telemetry trends")
    left,right = st.columns(2)
    with left:
        st.caption("Temperature (°C)")
        st.line_chart(filtered.pivot(index="id",columns="device",values="temperature"))
        st.caption("Failed logins")
        st.line_chart(filtered.pivot(index="id",columns="device",values="failed_logins"))
    with right:
        st.caption("Speed (RPM)")
        st.line_chart(filtered.pivot(index="id",columns="device",values="rpm"))
        st.caption("Network traffic (Mbps)")
        st.line_chart(filtered.pivot(index="id",columns="device",values="traffic"))
with incident_tab:
    incident_rows = [{"event_id":row["id"], "time_utc":row["timestamp"], "device":row["device"], **alert} for row in filtered.to_dict("records") for alert in row["alerts"]]
    if not incident_rows:
        st.success("No incidents in the selected events.")
    else:
        incidents = pd.DataFrame(incident_rows)
        category = st.selectbox("Category", ["All","Operational","Security"])
        if category != "All":
            incidents = incidents[incidents.category == category]
        st.dataframe(incidents.sort_values("event_id", ascending=False), hide_index=True, use_container_width=True)
with history:
    export = filtered.copy()
    export["alerts"] = export["alerts"].map(lambda alerts: "; ".join(a["message"] for a in alerts))
    st.dataframe(export.sort_values("id", ascending=False), hide_index=True, use_container_width=True)
    st.download_button("Download CSV report", export.to_csv(index=False), "industrial_security_report.csv", "text/csv")
    confirm = st.checkbox("Confirm deletion of your session events")
    if st.button("Clear session history", disabled=not confirm):
        reset()
        st.rerun()
with architecture:
    st.code("Synthetic devices → Python rules → Session event store → Dashboard (separate local SQLite REST API)", language="text")
    st.markdown("**Operational rules:** temperature ≥ 80°C; speed > 3000 RPM.\n\n**Security rules:** failed logins ≥ 5; traffic ≥ 800 Mbps.\n\nAll thresholds are illustrative, not validated industrial limits. The platform is an educational simulator, not a production IDS, PLC or safety controller.")
