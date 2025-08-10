import React, { useState, useEffect } from 'react';
import './Admin.css';

interface Stats {
  total_queries: number;
  unique_sessions: number;
  average_response_time: number;
  knowledge_base_size: number;
}

interface Query {
  id: string;
  query: string;
  response: string;
  timestamp: string;
  session_id: string;
  response_time: number;
}

function Admin() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [recentQueries, setRecentQueries] = useState<Query[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);

      const [statsResponse, queriesResponse] = await Promise.all([
        fetch('http://localhost:8000/admin/stats'),
        fetch('http://localhost:8000/admin/recent-queries')
      ]);

      if (!statsResponse.ok || !queriesResponse.ok) {
        throw new Error('Failed to fetch data');
      }

      const statsData = await statsResponse.json();
      const queriesData = await queriesResponse.json();

      setStats(statsData);
      setRecentQueries(queriesData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  const reloadKnowledgeBase = async () => {
    try {
      const response = await fetch('http://localhost:8000/admin/reload-kb', {
        method: 'POST'
      });

      if (!response.ok) {
        throw new Error('Failed to reload knowledge base');
      }

      alert('Knowledge base reloaded successfully!');
      fetchData(); // Refresh data
    } catch (err) {
      alert(`Error reloading knowledge base: ${err instanceof Error ? err.message : 'Unknown error'}`);
    }
  };

  if (loading) {
    return (
      <div className="admin-container">
        <div className="loading">Loading...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="admin-container">
        <div className="error">Error: {error}</div>
        <button onClick={fetchData} className="retry-button">Retry</button>
      </div>
    );
  }

  return (
    <div className="admin-container">
      <header className="admin-header">
        <h1>Admin Dashboard</h1>
        <button onClick={reloadKnowledgeBase} className="reload-button">
          Reload Knowledge Base
        </button>
      </header>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Queries</h3>
          <div className="stat-value">{stats?.total_queries || 0}</div>
        </div>
        
        <div className="stat-card">
          <h3>Unique Sessions</h3>
          <div className="stat-value">{stats?.unique_sessions || 0}</div>
        </div>
        
        <div className="stat-card">
          <h3>Avg Response Time</h3>
          <div className="stat-value">{stats?.average_response_time?.toFixed(2) || 0}ms</div>
        </div>
        
        <div className="stat-card">
          <h3>Knowledge Base Size</h3>
          <div className="stat-value">{stats?.knowledge_base_size || 0} docs</div>
        </div>
      </div>

      <div className="queries-section">
        <h2>Recent Queries</h2>
        {recentQueries.length === 0 ? (
          <p>No queries yet.</p>
        ) : (
          <div className="queries-list">
            {recentQueries.map((query) => (
              <div key={query.id} className="query-item">
                <div className="query-header">
                  <span className="query-time">
                    {new Date(query.timestamp).toLocaleString()}
                  </span>
                  <span className="query-session">
                    Session: {query.session_id.substring(0, 8)}...
                  </span>
                  <span className="query-response-time">
                    {query.response_time}ms
                  </span>
                </div>
                <div className="query-content">
                  <div className="query-text">
                    <strong>Query:</strong> {query.query}
                  </div>
                  <div className="query-response">
                    <strong>Response:</strong> {query.response}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default Admin;