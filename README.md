# Advanced RAG Document Query System

A full-stack application powered by Google's Gemini AI that allows users to upload documents and ask intelligent questions using state-of-the-art Retrieval-Augmented Generation (RAG) technology.

## 🚀 Features

- 📄 **Multi-format Support**: Upload PDF and Word documents
- 🧠 **Gemini AI Integration**: Powered by Google's latest Gemini 2.0 Flash model
- 🔍 **Semantic Search**: FAISS vector database for lightning-fast similarity search
- 🤖 **Intelligent Responses**: Context-aware answers with source attribution
- �️ **Source Tracking**: View relevant document chunks and source files
- �️ **Docsument Management**: Easy upload, view, and delete operations
- 📱 **Modern Interface**: Responsive React-based web application

## 🛠️ Tech Stack

**Backend (Python):**
- **FastAPI** - High-performance web framework
- **LangChain** - RAG pipeline orchestration
- **Google Gemini 2.0 Flash** - Advanced language model
- **FAISS** - Efficient vector similarity search
- **Google Embeddings** - Semantic document embeddings
- **PyPDF2 & python-docx** - Document text extraction

**Frontend (JavaScript):**
- **React 18** - Modern UI framework
- **Axios** - HTTP client for API communication
- **CSS3** - Responsive styling and animations

## ⚡ Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- Google API Key with Gemini access

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

4. **Get Google API Key:**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Ensure Gemini API access is enabled

5. **Test setup (optional):**
   ```bash
   python test_rag.py
   ```

6. **Start the server:**
   ```bash
   python main.py
   ```
   
   API available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm start
   ```
   
   Web app available at `http://localhost:3000`

## 📖 Usage

1. **Upload Documents**: Drag & drop or select PDF/Word files
2. **Ask Questions**: Type natural language queries about your documents
3. **Get AI Answers**: Receive intelligent responses with source citations
4. **Explore Sources**: View relevant document chunks and source files
5. **Manage Library**: Add or remove documents as needed

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/upload` | Upload document |
| `GET` | `/documents` | List uploaded documents |
| `DELETE` | `/documents/{doc_id}` | Delete specific document |
| `DELETE` | `/documents/all` | Delete all documents |
| `POST` | `/query` | Query documents with RAG |

## 🏗️ Architecture

### Advanced RAG Pipeline

1. **Document Ingestion**
   - Text extraction from PDF/Word files
   - Intelligent chunking with LangChain's RecursiveCharacterTextSplitter
   - Metadata preservation for source tracking

2. **Vector Storage**
   - Google's embedding-001 model for semantic embeddings
   - FAISS vector database for efficient similarity search
   - Dynamic document addition/removal

3. **Retrieval & Generation**
   - Semantic similarity search for relevant chunks
   - Context-aware prompt engineering
   - Gemini 2.0 Flash for intelligent response generation

### System Components

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   React UI      │───▶│   FastAPI        │───▶│   RAG Engine    │
│                 │    │   Backend        │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │                        │
                                ▼                        ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │   Document       │    │   FAISS Vector  │
                       │   Processor      │    │   Store         │
                       └──────────────────┘    └─────────────────┘
                                │                        │
                                ▼                        ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │   Text           │    │   Gemini 2.0    │
                       │   Extraction     │    │   Flash LLM     │
                       └──────────────────┘    └─────────────────┘
```

## ⚙️ Configuration

Key settings in `backend/config.py`:

- **GEMINI_MODEL**: `gemini-2.0-flash` (latest model)
- **EMBEDDING_MODEL**: `models/embedding-001` (Google embeddings)
- **CHUNK_SIZE**: 1000 characters per chunk
- **CHUNK_OVERLAP**: 200 characters overlap
- **RETRIEVAL_K**: 5 most relevant chunks
- **TEMPERATURE**: 0.3 (balanced creativity/accuracy)

## 🔧 Development

### Project Structure
```
├── backend/
│   ├── main.py              # FastAPI application
│   ├── rag_engine.py        # RAG pipeline with Gemini & FAISS
│   ├── document_processor.py # Document text extraction
│   ├── config.py            # Configuration management
│   ├── test_rag.py          # Setup validation script
│   └── .env.example         # Environment template
├── frontend/
│   ├── src/
│   │   ├── App.js           # Main React component
│   │   └── ...
│   └── package.json
└── requirements.txt         # Python dependencies
```

### Key Features

- **Modular Architecture**: Clean separation of concerns
- **Error Handling**: Comprehensive validation and error recovery
- **Configuration Management**: Centralized settings with validation
- **Memory Management**: Efficient document lifecycle handling
- **Responsive Design**: Mobile-friendly interface

## 🚨 Troubleshooting

**Common Issues:**

1. **API Key Error**: Ensure `GOOGLE_API_KEY` is set in `.env`
2. **Import Errors**: Run `pip install -r requirements.txt`
3. **Memory Issues**: Reduce `CHUNK_SIZE` for large documents
4. **Slow Responses**: Check internet connection for Gemini API calls

**Debug Steps:**
```bash
# Test backend setup
python backend/test_rag.py

# Check API health
curl http://localhost:8000/

# View logs
python backend/main.py  # Check console output
```

## 🔮 Future Enhancements

- **Multi-modal Support**: Image and table extraction from PDFs
- **Database Persistence**: PostgreSQL with vector extensions
- **User Authentication**: Multi-user document isolation
- **Advanced Analytics**: Query patterns and document insights
- **Streaming Responses**: Real-time answer generation
- **Custom Models**: Fine-tuned embeddings for domain-specific content

## 📄 License

MIT License - Open source and free to use, modify, and distribute.
=======

