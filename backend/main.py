from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import uuid
import logging 
from typing import List
import asyncio

logging.basicConfig(level=logging.INFO)

# Validate configuration on startup
try:
    from config import Config
    Config.validate_config()
    print("✅ Configuration validated successfully")
except Exception as e:
    print(f"❌ Configuration error: {e}")
    print("Please check your .env file and ensure GOOGLE_API_KEY is set")
    exit(1)

app = FastAPI(title="RAG Document API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (replace with database in production)
documents = {}
document_chunks = {}

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    relevant_chunks: List[str]
    source_documents: List[str]

@app.get("/")
async def root():
    return {"message": "RAG Document API is running"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload and process a document (PDF or Word)"""
    if not file.filename.lower().endswith(('.pdf', '.docx', '.doc')):
        raise HTTPException(status_code=400, detail="Only PDF and Word documents are supported")
    
    # Generate unique ID for document
    doc_id = str(uuid.uuid4())
    
    # Save file temporarily
    os.makedirs("uploads", exist_ok=True)
    file_path = f"uploads/{doc_id}_{file.filename}"
    
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    
    # Process document (extract text and create chunks)
    try:
        from document_processor import process_document
        from rag_engine import add_document_to_rag
        
        chunks = process_document(file_path)
        
        documents[doc_id] = {
            "filename": file.filename,
            "file_path": file_path,
            "chunks_count": len(chunks)
        }
        document_chunks[doc_id] = chunks
        
        # Add to RAG engine
        add_document_to_rag(doc_id, chunks, file.filename)
        
        return {
            "document_id": doc_id,
            "filename": file.filename,
            "chunks_created": len(chunks),
            "message": "Document uploaded and processed successfully"
        }
    except Exception as e:
        # Clean up file if processing fails
        if os.path.exists(file_path):
            os.remove(file_path)
        logging.exception(e)
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

@app.get("/documents")
async def list_documents():
    """List all uploaded documents"""
    return {"documents": documents}

@app.delete("/documents/{doc_id}")
async def delete_document(doc_id: str):
    """Delete a document"""
    if doc_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")
    
    from rag_engine import remove_document_from_rag
    
    # Remove file
    file_path = documents[doc_id]["file_path"]
    if os.path.exists(file_path):
        os.remove(file_path)
    
    # Remove from RAG engine
    remove_document_from_rag(doc_id)
    
    # Remove from memory
    del documents[doc_id]
    del document_chunks[doc_id]
    
    return {"message": "Document deleted successfully"}

@app.delete("/documents/all")
async def delete_all_docs():
    if (len(documents) == 0) and (len(document_chunks)==0):
        return {"message": "No Documents to delete!"}
    
    from rag_engine import remove_all_documents_from_rag
    
    # Remove all files
    for doc_id in list(documents.keys()):
        file_path = documents[doc_id]["file_path"]
        if os.path.exists(file_path):
            os.remove(file_path)
    
    # Remove from RAG engine
    remove_all_documents_from_rag()
    
    # Clear memory
    documents.clear()
    document_chunks.clear()
    
    return {"message": "All documents deleted successfully!"}



@app.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """Query all documents and return relevant information"""
    if not documents:
        raise HTTPException(status_code=400, detail="No documents uploaded")
    
    try:
        from rag_engine import search_and_generate
        result = search_and_generate(request.question, document_chunks, documents)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)