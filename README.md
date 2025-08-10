# Knowledge Base Chatbot

A local chatbot system that uses text files as a knowledge base and provides intelligent responses using OpenRouter API.

## Features

- **Local Knowledge Base**: Uses .txt files as knowledge sources
- **Semantic Search**: FAISS-powered vector search for finding relevant content
- **Natural Language Processing**: OpenRouter API integration for intelligent responses
- **Conversation Context**: Maintains conversation history per session
- **Admin Dashboard**: View query statistics and manage knowledge base
- **Responsive UI**: Works on desktop and mobile devices

## Architecture

- **Backend**: FastAPI (Python) with async endpoints
- **Frontend**: React with TypeScript and Vite
- **Vector Search**: FAISS with sentence-transformers
- **NLP**: OpenRouter API (supports various models)

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- OpenRouter API key (get from [openrouter.ai](https://openrouter.ai))

### Setup

1. **Clone and navigate to the project**
   ```bash
   cd chatbot-kb
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   ```

4. **Configuration**
   ```bash
   cd backend
   cp .env.example .env
   # Edit .env and add your OpenRouter API key
   ```

5. **Run the Application**

   **Terminal 1 - Backend:**
   ```bash
   cd backend
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   uvicorn main:app --reload
   ```

   **Terminal 2 - Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

6. **Access the Application**
   - Chat Interface: http://localhost:3000
   - Admin Dashboard: http://localhost:3000/admin
   - API Documentation: http://localhost:8000/docs

## Usage

### Adding Knowledge Base Files

1. Add `.txt` files to the `kb_samples/` directory
2. Restart the backend server to re-index the knowledge base
3. Or use the admin dashboard to reload the knowledge base

### API Endpoints

- `POST /api/chat` - Send a chat message
- `GET /api/admin/stats` - Get query statistics
- `GET /api/admin/recent-queries` - Get recent queries
- `POST /api/admin/reload-kb` - Reload knowledge base
- `GET /api/health` - Health check

## Project Structure

```
chatbot-kb/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── kb_manager.py        # Knowledge base management
│   ├── chat_engine.py       # Chat logic and OpenRouter integration
│   ├── query_logger.py      # Query logging and analytics
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── App.tsx          # Main chat interface
│   │   ├── Admin.tsx        # Admin dashboard
│   │   ├── App.css          # Chat styles
│   │   └── index.css        # Global styles
│   ├── package.json         # Node.js dependencies
│   └── vite.config.ts       # Vite configuration
├── kb_samples/              # Knowledge base text files
│   ├── company_info.txt
│   ├── product_features.txt
│   └── support_guidelines.txt
└── README.md               # This file
```

## Customization

### Changing the Knowledge Base Directory

Edit `KB_PATH` in `backend/.env` to point to your knowledge base directory.

### Modifying Text Chunking

Edit `CHUNK_SIZE` and `CHUNK_OVERLAP` in `backend/kb_manager.py` to adjust how documents are split.

### Changing the AI Model

Edit the model in `backend/chat_engine.py` in the `generate_response` method.

## Troubleshooting

### Common Issues

1. **"Module not found" errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`

2. **CORS errors**
   - Check that the backend is running on port 8000
   - Verify the frontend proxy configuration in `vite.config.ts`

3. **OpenRouter API errors**
   - Verify your API key in `backend/.env`
   - Check your OpenRouter account for rate limits

4. **Knowledge base not loading**
   - Ensure text files are in the correct directory
   - Check file permissions
   - Look for errors in the backend logs

## Development

### Adding New Features

1. **Backend**: Add new endpoints in `main.py`
2. **Frontend**: Add new components in `src/`
3. **Knowledge Base**: Add new text files to `kb_samples/`

### Testing

```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test
```

## License

MIT License - feel free to use this project for any purpose.