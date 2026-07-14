import os
import pickle
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
import faiss
import numpy as np

from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.schema import Document
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from config import Config

# Load environment variables
load_dotenv()

class RAGEngine:
    def __init__(self):
        # Validate configuration
        Config.validate_config()
        
        self.embeddings = GoogleGenerativeAIEmbeddings(model=Config.EMBEDDING_MODEL)
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE
        )
        self.vector_store = None
        self.retriever = None
        self.qa_chain = None
        self.document_metadata = {}
        
        # Initialize prompt template
        self.prompt_template = PromptTemplate(
            template="""Use the following pieces of context to answer the question at the end. 
            If you don't know the answer based on the context, just say that you don't know, 
            don't try to make up an answer.

            Context:
            {context}

            Question: {question}
            
            Answer: Provide a comprehensive answer based on the context above. If you reference specific information, 
            mention which document it came from when possible.""",
            input_variables=["context", "question"]
        )
    
    def add_documents(self, doc_id: str, chunks: List[str], filename: str):
        """Add document chunks to the vector store"""
        # Create Document objects with metadata
        documents = []
        for i, chunk in enumerate(chunks):
            doc = Document(
                page_content=chunk,
                metadata={
                    "doc_id": doc_id,
                    "filename": filename,
                    "chunk_id": i
                }
            )
            documents.append(doc)
        
        # Store document metadata
        self.document_metadata[doc_id] = {
            "filename": filename,
            "chunk_count": len(chunks)
        }
        
        # Create or update vector store
        if self.vector_store is None:
            self.vector_store = FAISS.from_documents(documents, self.embeddings)
        else:
            # Add new documents to existing vector store
            new_vector_store = FAISS.from_documents(documents, self.embeddings)
            self.vector_store.merge_from(new_vector_store)
        
        # Update retriever and QA chain
        self._update_retriever()
    
    def remove_document(self, doc_id: str):
        """Remove a document from the vector store"""
        if doc_id in self.document_metadata:
            del self.document_metadata[doc_id]
        
        # Rebuild vector store without the removed document
        if self.document_metadata:
            self._rebuild_vector_store()
        else:
            self.vector_store = None
            self.retriever = None
            self.qa_chain = None
    
    def remove_all_documents(self):
        """Remove all documents from the vector store"""
        self.vector_store = None
        self.retriever = None
        self.qa_chain = None
        self.document_metadata = {}
    
    def _rebuild_vector_store(self):
        """Rebuild vector store from remaining documents"""
        # This is a simplified approach - in production, you'd want to 
        # implement more efficient document removal
        remaining_docs = []
        
        if self.vector_store:
            # Get all documents and filter out the ones to remove
            all_docs = self.vector_store.docstore._dict.values()
            for doc in all_docs:
                if doc.metadata.get("doc_id") in self.document_metadata:
                    remaining_docs.append(doc)
        
        if remaining_docs:
            self.vector_store = FAISS.from_documents(remaining_docs, self.embeddings)
            self._update_retriever()
        else:
            self.vector_store = None
            self.retriever = None
            self.qa_chain = None
    
    def _update_retriever(self):
        """Update the retriever and QA chain"""
        if self.vector_store:
            self.retriever = self.vector_store.as_retriever(
                search_type="similarity",
                search_kwargs={"k": Config.RETRIEVAL_K}
            )
            
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=self.retriever,
                chain_type_kwargs={"prompt": self.prompt_template},
                return_source_documents=True
            )
    
    def query(self, question: str) -> Dict[str, Any]:
        """Query the RAG system"""
        if not self.qa_chain:
            return {
                "answer": "No documents have been uploaded yet. Please upload some documents first.",
                "relevant_chunks": [],
                "source_documents": []
            }
        
        try:
            # Get response from QA chain
            result = self.qa_chain({"query": question})
            
            # Extract relevant chunks and source documents
            relevant_chunks = []
            source_documents = set()
            
            for doc in result.get("source_documents", []):
                chunk_text = doc.page_content
                filename = doc.metadata.get("filename", "Unknown")
                
                # Truncate long chunks for display
                if len(chunk_text) > 200:
                    chunk_text = chunk_text[:200] + "..."
                
                relevant_chunks.append(chunk_text)
                source_documents.add(filename)
            
            return {
                "answer": result["result"],
                "relevant_chunks": relevant_chunks,
                "source_documents": list(source_documents)
            }
        
        except Exception as e:
            return {
                "answer": f"Error processing query: {str(e)}",
                "relevant_chunks": [],
                "source_documents": []
            }

# Global RAG engine instance
rag_engine = RAGEngine()

def add_document_to_rag(doc_id: str, chunks: List[str], filename: str):
    """Add document to RAG engine"""
    rag_engine.add_documents(doc_id, chunks, filename)

def remove_document_from_rag(doc_id: str):
    """Remove document from RAG engine"""
    rag_engine.remove_document(doc_id)

def remove_all_documents_from_rag():
    """Remove all documents from RAG engine"""
    rag_engine.remove_all_documents()

def search_and_generate(query: str, document_chunks: Dict[str, List[str]], documents: Dict[str, Any]) -> Dict[str, Any]:
    """Main RAG function: search and generate response using Gemini and FAISS"""
    return rag_engine.query(query)