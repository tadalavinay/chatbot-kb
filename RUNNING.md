# 🚀 Chatbot Knowledge Base - Running Guide

## ✅ System Status: FULLY OPERATIONAL

### 🌐 Access URLs
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Admin Panel**: http://localhost:5173/admin

### 🔧 Services Running
- **Backend**: FastAPI server on port 8000 ✅
- **Frontend**: Vite/React dev server on port 5173 ✅
- **Knowledge Base**: 1 sample file loaded ✅

### 📁 Project Structure
```
chatbot-kb/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main API server
│   ├── kb_manager.py       # Knowledge base management
│   ├── chat_engine.py      # Chat processing logic
│   ├── query_logger.py     # Query logging & analytics
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.tsx        # Main chat interface
│   │   ├── Admin.tsx      # Admin dashboard
│   │   └── api.ts         # API client
│   └── package.json       # Node.js dependencies
├── knowledge_base/        # Your text files go here
└── docker-compose.yml     # Docker deployment
```

### 🧪 Quick Test Commands
```bash
# Test backend health
curl http://localhost:8000/health

# Test chat endpoint
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What is this about?","session_id":"test123"}'

# View admin stats
curl http://localhost:8000/admin/stats
```

### 🔑 Next Steps
1. **Add your OpenRouter API key** to `backend/.env`:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

2. **Add your text files** to the `knowledge_base/` directory

3. **Restart the backend** to index new files:
   ```bash
   cd backend && python main.py
   ```

### 🐳 Docker Deployment (Optional)
```bash
# Build and run with Docker
docker-compose up --build

# Access at http://localhost:3000 (frontend)
# API at http://localhost:8000
```

### 📊 Features Available
- ✅ Chat interface with context memory
- ✅ Semantic search across text files
- ✅ Admin dashboard with query analytics
- ✅ Session-based conversation history
- ✅ Real-time query logging
- ✅ Vector embeddings with FAISS
- ✅ OpenRouter API integration

### 🆘 Troubleshooting
- **Port 8000 busy**: Change in `backend/main.py` line 180
- **Port 5173 busy**: Change in `frontend/vite.config.ts` line 8
- **CORS issues**: Check backend CORS settings in `main.py`
- **Missing dependencies**: Run `pip install -r backend/requirements.txt` and `npm install` in frontend

### 🎯 Ready to Use!
Your chatbot knowledge base system is now fully operational. Start by:
1. Adding your OpenRouter API key
2. Adding text files to the knowledge_base folder
3. Testing the chat interface at http://localhost:5173