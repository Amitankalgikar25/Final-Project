import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [logs, setLogs] = useState([]);
  const [snapshots, setSnapshots] = useState([]);

  // Fetch logs
  const fetchLogs = async () => {
    const res = await axios.get("http://127.0.0.1:8000/logs");
    setLogs(res.data);
  };

  // Fetch snapshots
  const fetchSnapshots = async () => {
    const res = await axios.get("http://127.0.0.1:8000/snapshots");
    setSnapshots(res.data);
  };

  useEffect(() => {
    fetchLogs();
    fetchSnapshots();

    const interval = setInterval(() => {
      fetchLogs();
      fetchSnapshots();
    }, 2000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="bg-gray-900 text-white min-h-screen p-5">
      <h1 className="text-3xl font-bold mb-5">
        🚨 Intelligent Surveillance Dashboard
      </h1>

      {/* Metrics */}
      <div className="grid grid-cols-3 gap-4 mb-6">
        <div className="bg-gray-800 p-4 rounded-xl">
          <h2>Total Alerts</h2>
          <p className="text-2xl">{logs.length}</p>
        </div>

        <div className="bg-red-600 p-4 rounded-xl">
          <h2>Intrusions</h2>
          <p className="text-2xl">
            {logs.filter(l => l.event === "INTRUSION").length}
          </p>
        </div>

        <div className="bg-orange-500 p-4 rounded-xl">
          <h2>Loitering</h2>
          <p className="text-2xl">
            {logs.filter(l => l.event === "LOITERING").length}
          </p>
        </div>
      </div>

      {/* Logs */}
      <div className="bg-gray-800 p-4 rounded-xl mb-6">
        <h2 className="text-xl mb-3">🚨 Alerts</h2>
        {logs.slice(-10).reverse().map((log, i) => (
          <div key={i} className="border-b py-2">
            [{log.time}] {log.event} - ID {log.id}
          </div>
        ))}
      </div>

      {/* Snapshots */}
      <div className="bg-gray-800 p-4 rounded-xl">
        <h2 className="text-xl mb-3">📸 Snapshots</h2>
        <div className="grid grid-cols-4 gap-2">
          {snapshots.map((img, i) => (
            <img
              key={i}
              src={`http://127.0.0.1:8000/snapshots/${img}`}
              alt=""
              className="rounded-lg"
            />
          ))}
        </div>
      </div>
    </div>
  );
}

export default App;
