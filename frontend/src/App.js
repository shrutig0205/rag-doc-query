import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';
import DocumentUpload from './components/DocumentUpload';
import DocumentList from './components/DocumentList';
import QueryInterface from './components/QueryInterface';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [documents, setDocuments] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDocuments();
  }, []);

  const fetchDocuments = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/documents`);
      setDocuments(response.data.documents);
    } catch (err) {
      setError('Failed to fetch documents');
      console.error('Error fetching documents:', err);
    }
  };

  const handleDocumentUploaded = () => {
    fetchDocuments();
  };

  const handleDocumentDeleted = () => {
    fetchDocuments();
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>RAG Document Query System</h1>
        <p>Upload documents and ask questions to get AI-powered answers</p>
      </header>

      <main className="App-main">
        {error && <div className="error-message">{error}</div>}
        
        <div className="app-grid">
          <div className="left-panel">
            <DocumentUpload 
              onDocumentUploaded={handleDocumentUploaded}
              setLoading={setLoading}
              setError={setError}
            />
            
            <DocumentList 
              documents={documents}
              onDocumentDeleted={handleDocumentDeleted}
              setLoading={setLoading}
              setError={setError}
            />
          </div>

          <div className="right-panel">
            <QueryInterface 
              hasDocuments={Object.keys(documents).length > 0}
              setLoading={setLoading}
              setError={setError}
            />
          </div>
        </div>
      </main>

      {loading && (
        <div className="loading-overlay">
          <div className="loading-spinner">Processing...</div>
        </div>
      )}
    </div>
  );
}

export default App;