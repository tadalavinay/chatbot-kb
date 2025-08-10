# 🔄 Chatbot Restart Guide - After Mac Restart

## Quick Start (2-Minute Setup)

### Step 1: Open Terminal
- Press `Cmd + Space`, type "terminal", press Enter
- Or open Terminal from Applications > Utilities

### Step 2: Start Backend (Terminal 1)
```bash
cd /Users/vinaytadala/Desktop/chatbot-kb/backend
source venv/bin/activate
python main.py
```

### Step 3: Start Frontend (Terminal 2)
```bash
cd /Users/vinaytadala/Desktop/chatbot-kb/frontend
npm run dev
```

### Step 4: Access Your Chatbot
- **Chat Interface**: http://localhost:3000
- **Admin Dashboard**: http://localhost:3000/admin
- **API Documentation**: http://localhost:8000/docs

---

## Detailed Step-by-Step Instructions

### 🔧 Prerequisites Check
Before starting, ensure you have:
- [ ] OpenRouter API key in `backend/.env`
- [ ] Node.js installed (for frontend)
- [ ] Python 3.13+ installed (for backend)

### 📋 Complete Restart Process

#### 1. **Open Terminal Windows**
Open **two separate terminal windows** (or tabs):
- **Terminal 1**: For backend
- **Terminal 2**: For frontend

#### 2. **Backend Setup (Terminal 1)**
```bash
# Navigate to backend directory
cd /Users/vinaytadala/Desktop/chatbot-kb/backend

# Activate Python virtual environment
source venv/bin/activate

# Start the backend server
python main.py
```
**Expected output**: You should see "Application startup complete" and "Uvicorn running on http://0.0.0.0:8000"

#### 3. **Frontend Setup (Terminal 2)**
```bash
# Navigate to frontend directory
cd /Users/vinaytadala/Desktop/chatbot-kb/frontend

# Start the development server
npm run dev
```
**Expected output**: You should see "VITE v4.x.x" and "Local: http://localhost:3000/"

#### 4. **Verify Everything Works**
- **Test Chat**: Open http://localhost:3000 and ask "What is strategic management?"
- **Test Admin**: Open http://localhost:3000/admin to see query statistics
- **Test API**: Visit http://localhost:8000/docs for interactive API documentation

---

## 🚨 Troubleshooting Common Issues

### Issue: "python: command not found"
**Solution**: Install Python 3.13+ from python.org or use Homebrew:
```bash
brew install python@3.13
```

### Issue: "npm: command not found"
**Solution**: Install Node.js from nodejs.org or use Homebrew:
```bash
brew install node
```

### Issue: "No module named 'fastapi'"
**Solution**: Reinstall backend dependencies:
```bash
cd /Users/vinaytadala/Desktop/chatbot-kb/backend
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "Port already in use"
**Solution**: Kill processes using the ports:
```bash
# Kill backend port 8000
lsof -ti:8000 | xargs kill -9

# Kill frontend port 3000
lsof -ti:3000 | xargs kill -9
```

---

## 🎯 One-Command Startup Script

For even faster startup, you can create a simple script:

### Create Quick Start Script
```bash
# Save this as ~/start-chatbot.sh
#!/bin/bash
echo "Starting Chatbot..."

# Start backend in background
cd /Users/vinaytadala/Desktop/chatbot-kb/backend
source venv/bin/activate
python main.py &

# Wait 3 seconds for backend to start
sleep 3

# Start frontend
cd /Users/vinaytadala/Desktop/chatbot-kb/frontend
npm run dev
```

### Make it executable:
```bash
chmod +x ~/start-chatbot.sh
```

### Use it:
```bash
~/start-chatbot.sh
```

---

## 📱 Mobile Access (Optional)

To access from your phone/tablet on the same network:
1. Find your Mac's IP: `ifconfig | grep inet`
2. Use: `http://YOUR_IP:3000` (replace YOUR_IP with actual IP)

---

## 🔄 Daily Workflow

1. **Morning**: Run the 3 commands above
2. **Add Knowledge**: Drop .txt files into `kb_samples/` folder
3. **Reload**: Visit http://localhost:8000/admin/reload-kb to reindex
4. **Evening**: Close terminal windows or press `Ctrl+C` in each

---

## 📞 Support Commands

Check if services are running:
```bash
# Check backend
curl http://localhost:8000/health

# Check frontend
curl -I http://localhost:3000
```

View recent logs:
```bash
# Backend logs (in backend folder)
tail -f logs/chatbot.log

# Frontend logs (in frontend folder)
npm run dev -- --host