import React, { useState } from 'react';
import axios from 'axios';
import './DocumentUpload.css';

const API_BASE_URL = 'http://localhost:8000';

function DocumentUpload({ onDocumentUploaded, setLoading, setError }) {
  const [dragActive, setDragActive] = useState(false);
  const [uploadStatus, setUploadStatus] = useState('');

  const handleFiles = async (files) => {
    const file = files[0];
    if (!file) return;

    // Validate file type
    const allowedTypes = ['.pdf', '.docx', '.doc'];
    const fileExtension = '.' + file.name.split('.').pop().toLowerCase();
    
    if (!allowedTypes.includes(fileExtension)) {
      setError('Please upload only PDF or Word documents');
      return;
    }

    setLoading(true);
    setError('');
    setUploadStatus('Uploading...');

    try {
      const formData = new FormData();
      formData.append('file', file);

      const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setUploadStatus(`✓ ${response.data.message}`);
      onDocumentUploaded();
      
      // Clear status after 3 seconds
      setTimeout(() => setUploadStatus(''), 3000);
    } catch (err) {
      const errorMsg = err.response?.data?.detail || 'Failed to upload document';
      setError(errorMsg);
      setUploadStatus('');
    } finally {
      setLoading(false);
    }
  };

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFiles(e.dataTransfer.files);
    }
  };

  const handleChange = (e) => {
    e.preventDefault();
    if (e.target.files && e.target.files[0]) {
      handleFiles(e.target.files);
    }
  };

  return (
    <div className="document-upload">
      <h2>Upload Documents</h2>
      
      <div
        className={`upload-area ${dragActive ? 'drag-active' : ''}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <input
          type="file"
          id="file-upload"
          accept=".pdf,.docx,.doc"
          onChange={handleChange}
          className="file-input"
        />
        
        <label htmlFor="file-upload" className="upload-label">
          <div className="upload-icon">📄</div>
          <div className="upload-text">
            <strong>Click to upload</strong> or drag and drop
          </div>
          <div className="upload-subtext">
            PDF, DOC, DOCX files only
          </div>
        </label>
      </div>

      {uploadStatus && (
        <div className={`upload-status ${uploadStatus.startsWith('✓') ? 'success' : ''}`}>
          {uploadStatus}
        </div>
      )}
    </div>
  );
}

export default DocumentUpload;