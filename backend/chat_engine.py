import os
import asyncio
import json
import logging
from typing import Dict, List, Optional
import httpx
from datetime import datetime
import uuid

logger = logging.getLogger(__name__)

class ChatEngine:
    def __init__(self):
        self.openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
        self.openrouter_base_url = "https://openrouter.ai/api/v1"
        self.sessions = {}  # Simple in-memory session storage
        
    async def get_response(self, message: str, kb_manager, session_id: Optional[str] = None) -> Dict:
        """Generate response using OpenRouter API and knowledge base"""
        
        # Create or get session
        if session_id is None:
            session_id = str(uuid.uuid4())
        
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                'history': [],
                'created_at': datetime.now()
            }
        
        # Search knowledge base
        search_results = await kb_manager.search(message, top_k=3)
        
        # Prepare context from search results
        context_parts = []
        sources = []
        
        for result in search_results:
            if result['score'] > 0.3:  # Threshold for relevance
                context_parts.append(f"From {result['metadata']['file_name']}: {result['content']}")
                sources.append({
                    'file': result['metadata']['file_name'],
                    'snippet': result['content'][:200] + "...",
                    'score': result['score']
                })
        
        if not context_parts:
            # No relevant content found
            return {
                'response': "I couldn't find relevant information in the knowledge base. Please try rephrasing your question or contact support for assistance.",
                'sources': [],
                'session_id': session_id,
                'confidence': 0.0
            }
        
        # Build conversation history
        history = self.sessions[session_id]['history']
        history_text = ""
        for h in history[-5:]:  # Last 5 messages
            history_text += f"User: {h['user']}\nAssistant: {h['assistant']}\n"
        
        # Prepare prompt
        context = "\n\n".join(context_parts)
        prompt = f"""You are a helpful assistant that answers questions based on the provided knowledge base documents.

Knowledge Base Context:
{context}

Conversation History:
{history_text}

Current Question: {message}

Please provide a concise and accurate answer based only on the provided knowledge base documents. If the information isn't available in the context, say so. Include file references when relevant.

Answer:"""

        # Call OpenRouter API
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                headers = {
                    "Authorization": f"Bearer {self.openrouter_api_key}",
                    "HTTP-Referer": "http://localhost:8000",
                    "X-Title": "Chatbot KB"
                }
                
                payload = {
                    "model": "openai/gpt-3.5-turbo",
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 500,
                    "temperature": 0.3
                }
                
                response = await client.post(
                    f"{self.openrouter_base_url}/chat/completions",
                    headers=headers,
                    json=payload
                )
                
                if response.status_code != 200:
                    logger.error(f"OpenRouter API error: {response.text}")
                    return {
                        'response': "I'm having trouble processing your request. Please try again later.",
                        'sources': [],
                        'session_id': session_id,
                        'confidence': 0.0
                    }
                
                result = response.json()
                answer = result['choices'][0]['message']['content'].strip()
                
                # Calculate confidence based on search scores
                confidence = max([s['score'] for s in sources]) if sources else 0.0
                
                # Update session history
                self.sessions[session_id]['history'].append({
                    'user': message,
                    'assistant': answer,
                    'timestamp': datetime.now()
                })
                
                # Keep only last 20 messages
                if len(self.sessions[session_id]['history']) > 20:
                    self.sessions[session_id]['history'] = self.sessions[session_id]['history'][-20:]
                
                return {
                    'response': answer,
                    'sources': sources,
                    'session_id': session_id,
                    'confidence': confidence
                }
                
        except Exception as e:
            logger.error(f"Error calling OpenRouter API: {str(e)}")
            return {
                'response': "I'm experiencing technical difficulties. Please try again later.",
                'sources': [],
                'session_id': session_id,
                'confidence': 0.0
            }
    
    def reset_session(self, session_id: str):
        """Reset conversation context for a session"""
        if session_id in self.sessions:
            self.sessions[session_id]['history'] = []
            return True
        return False