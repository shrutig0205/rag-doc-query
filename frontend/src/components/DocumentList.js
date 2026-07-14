import React from 'react';
import axios from 'axios';
import './DocumentList.css';

const API_BASE_URL = 'http://localhost:8000';

function DocumentList({ documents, onDocumentDeleted, setLoading, setError }) {
  const handleDelete = async (docId, filename) => {
    if (!window.confirm(`Are you sure you want to delete "${filename}"?`)) {
      return;
    }

    setLoading(true);
    setError('');

    try {
      await axios.delete(`${API_BASE_URL}/documents/${docId}`);
      onDocumentDeleted();
    } catch (err) {
      const errorMsg = err.response?.data?.detail || 'Failed to delete document';
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const documentEntries = Object.entries(documents);

  return (
    <div className="document-list">
      <h2>Uploaded Documents ({documentEntries.length})</h2>
      
      {documentEntries.length === 0 ? (
        <div className="no-documents">
          <div className="no-documents-icon">📚</div>
          <p>No documents uploaded yet</p>
          <p className="no-documents-subtext">Upload some documents to get started</p>
        </div>
      ) : (
        <div className="documents-grid">
          {documentEntries.map(([docId, doc]) => (
            <div key={docId} className="document-card">
              <div className="document-info">
                <div className="document-icon">
                  {doc.filename.toLowerCase().endsWith('.pdf') ? '📄' : '📝'}
                </div>
                <div className="document-details">
                  <div className="document-name" title={doc.filename}>
                    {doc.filename}
                  </div>
                  <div className="document-meta">
                    {doc.chunks_count} chunks created
                  </div>
                </div>
              </div>
              
              <button
                className="delete-button"
                onClick={() => handleDelete(docId, doc.filename)}
                title="Delete document"
              >
                🗑️
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default DocumentList;