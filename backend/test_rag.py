#!/usr/bin/env python3
"""
Simple test script to verify RAG setup
"""

import os
import sys
from dotenv import load_dotenv

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing imports...")
    
    try:
        import langchain
        print("✅ LangChain imported successfully")
    except ImportError as e:
        print(f"❌ LangChain import failed: {e}")
        return False
    
    try:
        import langchain_google_genai
        print("✅ LangChain Google GenAI imported successfully")
    except ImportError as e:
        print(f"❌ LangChain Google GenAI import failed: {e}")
        return False
    
    try:
        import faiss
        print("✅ FAISS imported successfully")
    except ImportError as e:
        print(f"❌ FAISS import failed: {e}")
        return False
    
    try:
        import sentence_transformers
        print("✅ Sentence Transformers imported successfully")
    except ImportError as e:
        print(f"❌ Sentence Transformers import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration"""
    print("\nTesting configuration...")
    
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ GOOGLE_API_KEY not found in environment")
        print("Please create a .env file with your Google API key")
        return False
    
    if api_key == "your_gemini_api_key_here":
        print("❌ Please replace the placeholder API key with your actual key")
        return False
    
    print("✅ Configuration looks good")
    return True

def test_rag_engine():
    """Test RAG engine initialization"""
    print("\nTesting RAG engine...")
    
    try:
        from rag_engine import RAGEngine
        engine = RAGEngine()
        print("✅ RAG engine initialized successfully")
        return True
    except Exception as e:
        print(f"❌ RAG engine initialization failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Testing RAG Backend Setup\n")
    
    tests = [
        ("Package Imports", test_imports),
        ("Configuration", test_config),
        ("RAG Engine", test_rag_engine)
    ]
    
    all_passed = True
    
    for test_name, test_func in tests:
        if not test_func():
            all_passed = False
    
    print("\n" + "="*50)
    if all_passed:
        print("🎉 All tests passed! Your RAG backend is ready to use.")
        print("Run 'python main.py' to start the server.")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()