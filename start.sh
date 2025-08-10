#!/bin/bash
# Chatbot Quick Start Script
# Usage: ./start.sh

echo "🚀 Starting Knowledge Base Chatbot..."
echo "====================================="

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to check if port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null 2>&1; then
        echo -e "${YELLOW}Port $1 is already in use. Killing existing process...${NC}"
        lsof -ti:$1 | xargs kill -9 2>/dev/null || true
        sleep 2
    fi
}

# Check and free ports
check_port 8000
check_port 3000

# Start backend
echo -e "${GREEN}Starting Backend (Port 8000)...${NC}"
cd "$(dirname "$0")/backend"
source venv/bin/activate
python main.py > backend.log 2>&1 &
BACKEND_PID=$!

# Wait for backend to start
echo "Waiting for backend to initialize..."
sleep 5

# Check if backend started successfully
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✅ Backend started successfully${NC}"
else
    echo -e "${YELLOW}⚠️  Backend might still be starting...${NC}"
fi

# Start frontend
echo -e "${GREEN}Starting Frontend (Port 3000)...${NC}"
cd "$(dirname "$0")/frontend"
npm run dev > frontend.log 2>&1 &
FRONTEND_PID=$!

# Wait for frontend
sleep 3

echo ""
echo "====================================="
echo -e "${GREEN}🎉 Chatbot is starting up!${NC}"
echo ""
echo "📱 Access your chatbot:"
echo "   • Chat: http://localhost:3000"
echo "   • Admin: http://localhost:3000/admin"
echo "   • API Docs: http://localhost:8000/docs"
echo ""
echo "📊 Check logs:"
echo "   • Backend: tail -f backend/backend.log"
echo "   • Frontend: tail -f frontend/frontend.log"
echo ""
echo "🛑 To stop everything:"
echo "   • Press Ctrl+C in this terminal"
echo "   • Or run: kill $BACKEND_PID $FRONTEND_PID"

# Keep script running
wait