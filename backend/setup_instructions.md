# RAG Backend Setup Instructions

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Google API Key** for Gemini model

## Setup Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit the `.env` file and add your Google API key:
   ```
   GOOGLE_API_KEY=your_actual_gemini_api_key_here
   ```

### 3. Get Google API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the key and paste it in your `.env` file

### 4. Run the Application

```bash
python main.py
```

The server will start on `http://localhost:8000`

## API Endpoints

- `GET /` - Health check
- `POST /upload` - Upload PDF or Word documents
- `GET /documents` - List uploaded documents
- `DELETE /documents/{doc_id}` - Delete specific document
- `DELETE /documents/all` - Delete all documents
- `POST /query` - Query documents using RAG

## Features

- **Gemini Pro LLM** for intelligent responses
- **FAISS Vector Database** for efficient similarity search
- **Sentence Transformers** for document embeddings
- **LangChain** for RAG pipeline orchestration
- **Support for PDF and Word documents**

## Troubleshooting

1. **Import Error**: Make sure all dependencies are installed
2. **API Key Error**: Verify your Google API key is correct and has Gemini access
3. **Memory Issues**: For large documents, consider reducing chunk size in config.py