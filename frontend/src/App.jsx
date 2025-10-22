import React, { useState } from 'react';
import ChatBox from './components/ChatBox';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('chat');

  return (
    <div className="App">
      <header className="App-header">
        <h1>Airline Customer Support</h1>
        <div className="tabs">
          <button 
            className={`tab ${activeTab === 'chat' ? 'active' : ''}`}
            onClick={() => setActiveTab('chat')}
          >
            Chat
          </button>
          <button 
            className={`tab ${activeTab === 'analytics' ? 'active' : ''}`}
            onClick={() => setActiveTab('analytics')}
          >
            Analytics
          </button>
        </div>
      </header>
      <main>
        {activeTab === 'chat' ? <ChatBox /> : <Dashboard />}
      </main>
    </div>
  );
}

export default App;