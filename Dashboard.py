import streamlit as st
import pandas as pd

log_file = "logs/alerts.txt"

st.title("🚨 Surveillance Dashboard")

# Read logs
try:
    with open(log_file, "r") as f:
        lines = f.readlines()

    data = []

    for line in lines:
        parts = line.strip().split("] ")
        timestamp = parts[0].replace("[", "")
        event_info = parts[1]

        event_type, id_part = event_info.split(" - ")
        track_id = id_part.replace("ID ", "")

        data.append([timestamp, event_type, track_id])

    df = pd.DataFrame(data, columns=["Time", "Event", "ID"])

    st.subheader("📊 Event Logs")
    st.dataframe(df)

    # Metrics
    st.subheader("📈 Summary")

    st.write("Total Alerts:", len(df))
    st.write("Intrusions:", (df["Event"] == "INTRUSION").sum())
    st.write("Loitering:", (df["Event"] == "LOITERING").sum())

except:
    st.warning("No logs available yet.")