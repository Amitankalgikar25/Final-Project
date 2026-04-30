import React, { useEffect, useState } from "react";
import axios from "axios";

export default function App() {
  const [logs, setLogs] = useState([]);
  const [snapshots, setSnapshots] = useState([]);

  const fetchLogs = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/logs");
      setLogs(res.data);
    } catch (e) {
      setLogs([]);
    }
  };

  const fetchSnapshots = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/snapshots");
      setSnapshots(res.data);
    } catch (e) {
      setSnapshots([]);
    }
  };

  useEffect(() => {
    fetchLogs();
    fetchSnapshots();
    const id = setInterval(() => {
      fetchLogs();
      fetchSnapshots();
    }, 2000);
    return () => clearInterval(id);
  }, []);

  return (
    <div style={{ padding: 20, fontFamily: "Arial, sans-serif" }}>
      <h1>Intelligent Surveillance Dashboard</h1>
      <section>
        <h2>Alerts</h2>
        <ul>
          {logs.slice(-10).reverse().map((l, i) => (
            <li key={i}>[{l.time}] {l.event} - ID {l.id}</li>
          ))}
        </ul>
      </section>

      <section>
        <h2>Snapshots</h2>
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
          {snapshots.map((s, i) => (
            <img key={i} src={`http://127.0.0.1:8000/snapshots/${s}`} alt="" width={120} />
          ))}
        </div>
      </section>
    </div>
  );
}
