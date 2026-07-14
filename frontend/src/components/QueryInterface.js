import React, { useState } from 'react';
import axios from 'axios';
import './QueryInterface.css';

const API_BASE_URL = 'http://localhost:8000';

function QueryInterface({ hasDocuments, setLoading, setError }) {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!query.trim()) {
      setError('Please enter a question');
      return;
    }

    setLoading(true);
    setError('');
    setResults(null);

    try {
      const response = await axios.post(`${API_BASE_URL}/query`, {
        question: query.trim()
      });

      setResults(response.data);
    } catch (err) {
      const errorMsg = err.response?.data?.detail || 'Failed to process query';
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  if (!hasDocuments) {
    return (
      <div className="query-interface">
        <h2>Ask Questions</h2>
        <div className="no-documents-message">
          <div className="no-documents-message-icon">❓</div>
          <p>Upload some documents first to start asking questions</p>
        </div>
      </div>
    );
  }

  return (
    <div className="query-interface">
      <h2>Ask Questions</h2>
      
      <form onSubmit={handleSubmit} className="query-form">
        <textarea
          className="query-input"
          placeholder="Ask a question about your uploaded documents..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          rows={4}
        />
        
        <button 
          type="submit" 
          className="query-button"
          disabled={!query.trim()}
        >
          Ask Question
        </button>
      </form>

      {results && (
        <div className="query-results">
          <div className="answer-section">
            <h3>
              <span>💡</span>
              Answer
            </h3>
            <div className="answer-text">
              {results.answer}
            </div>
          </div>

          {results.relevant_chunks && results.relevant_chunks.length > 0 && (
            <div className="chunks-section">
              <h3>
                <span>📋</span>
                Relevant Information ({results.relevant_chunks.length})
              </h3>
              <div className="chunks-list">
                {results.relevant_chunks.map((chunk, index) => (
                  <div key={index} className="chunk-item">
                    {chunk}
                  </div>
                ))}
              </div>
            </div>
          )}

          {results.source_documents && results.source_documents.length > 0 && (
            <div className="sources-section">
              <h3>
                <span>📚</span>
                Source Documents
              </h3>
              <div className="sources-list">
                {results.source_documents.map((source, index) => (
                  <span key={index} className="source-tag">
                    {source}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default QueryInterface;