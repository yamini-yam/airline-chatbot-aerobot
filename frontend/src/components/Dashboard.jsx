import React, { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';
import { getAnalytics } from '../services/api';
import './Dashboard.css';

function Dashboard() {
  const [analytics, setAnalytics] = useState({
    total_queries: 0,
    queries_by_intent: {},
    avg_response_time: 0
  });

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const data = await getAnalytics();
        setAnalytics(data);
      } catch (error) {
        console.error('Error fetching analytics:', error);
      }
    };

    fetchAnalytics();
    // Refresh analytics every 30 seconds
    const interval = setInterval(fetchAnalytics, 30000);
    return () => clearInterval(interval);
  }, []);

  const chartData = Object.entries(analytics.queries_by_intent).map(([intent, count]) => ({
    intent,
    queries: count
  }));

  return (
    <div className="dashboard">
      <div className="stats">
        <div className="stat-card">
          <h3>Total Queries</h3>
          <p>{analytics.total_queries}</p>
        </div>
        <div className="stat-card">
          <h3>Average Response Time</h3>
          <p>{analytics.avg_response_time.toFixed(2)}s</p>
        </div>
      </div>

      <div className="chart">
        <h3>Queries by Intent</h3>
        <BarChart width={600} height={300} data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="intent" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="queries" fill="#8884d8" />
        </BarChart>
      </div>
    </div>
  );
}

export default Dashboard;