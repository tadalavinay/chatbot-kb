from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import json
import asyncio
from datetime import datetime
from typing import List, Dict, Optional
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from kb_manager import KnowledgeBaseManager
from chat_engine import ChatEngine
from query_logger import QueryLogger

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Chatbot KB API", version="1.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
kb_manager = KnowledgeBaseManager()
chat_engine = ChatEngine()
query_logger = QueryLogger()

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class Source(BaseModel):
    file: str
    snippet: str
    score: float

class ChatResponse(BaseModel):
    response: str
    sources: List[Source]
    session_id: str
    confidence: float

@app.on_event("startup")
async def startup_event():
    """Initialize knowledge base on startup"""
    kb_path = os.getenv("KB_PATH", "../kb_samples")
    logger.info(f"Loading knowledge base from: {kb_path}")
    await kb_manager.load_knowledge_base(kb_path)
    logger.info("Knowledge base loaded successfully")

@app.get("/")
async def root():
    return {"message": "Chatbot KB API is running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Process chat message and return response"""
    try:
        # Log the query
        query_logger.log_query(request.message, request.session_id)
        
        # Get response from chat engine
        response_data = await chat_engine.get_response(
            request.message, 
            kb_manager, 
            request.session_id
        )
        
        return ChatResponse(**response_data)
    
    except Exception as e:
        logger.error(f"Error processing chat: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/admin/stats")
async def get_admin_stats():
    """Get basic statistics for admin view"""
    return query_logger.get_stats()

@app.get("/admin/recent-queries")
async def get_recent_queries(limit: int = 50):
    """Get recent queries for admin view"""
    return query_logger.get_recent_queries(limit)

@app.post("/admin/reload-kb")
async def reload_knowledge_base():
    """Reload the knowledge base (admin endpoint)"""
    try:
        kb_path = os.getenv("KB_PATH", "../kb_samples")
        await kb_manager.load_knowledge_base(kb_path)
        return {"message": "Knowledge base reloaded successfully"}
    except Exception as e:
        logger.error(f"Error reloading KB: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "kb_loaded": kb_manager.is_loaded(),
        "kb_files": len(kb_manager.get_files())
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)