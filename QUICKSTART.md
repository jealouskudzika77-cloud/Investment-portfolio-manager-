# Quick Start Guide - Portfolio Manager AI Agent

## ⚡ 5-Minute Setup

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

Or use VS Code task: 
- Press `Ctrl+Shift+B` (Windows/Linux) or `Cmd+Shift+B` (Mac)
- Select "Install Dependencies"

### Step 2: Create Environment File
```bash
copy .env.example .env
```

Edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=your_key_here
```

Get your free API key at: https://console.anthropic.com

### Step 3: Initialize Database
```bash
python create_db.py
```

Or use VS Code task:
- Press `Ctrl+Shift+D` to open Debug panel
- Select "Initialize Database" from run dropdown

### Step 4: Start the Server
```bash
python app.py
```

Or use VS Code task:
- Press `Ctrl+Shift+D`
- Select "Portfolio Manager Server" from run dropdown
- Click the play button

The server will start at: **http://localhost:5000**

## 🧪 Test the API

### Create a User
```bash
curl -X POST http://localhost:5000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username":"investor1","email":"test@example.com"}'
```

### Create a Portfolio
```bash
curl -X POST http://localhost:5000/api/portfolios/ \
  -H "Content-Type: application/json" \
  -d '{"user_id":1,"name":"My Portfolio","initial_investment":10000}'
```

### Add an Investment
```bash
curl -X POST http://localhost:5000/api/investments/ \
  -H "Content-Type: application/json" \
  -d '{"portfolio_id":1,"symbol":"AAPL","name":"Apple","asset_type":"stock","quantity":10,"purchase_price":150}'
```

### Chat with AI
```bash
curl -X POST http://localhost:5000/api/chat/message \
  -H "Content-Type: application/json" \
  -d '{"user_id":1,"message":"Analyze my portfolio","portfolio_id":1}'
```

### Analyze Portfolio Revenue
```bash
curl -X POST http://localhost:5000/api/analysis/portfolio/1 \
  -H "Content-Type: application/json" \
  -d '{"analysis_type":"monthly"}'
```

## 📊 Full API Documentation

See **README.md** for complete API documentation and examples.

## 🔧 VS Code Commands

- `Ctrl+Shift+B` - Install dependencies (Build task)
- `Ctrl+Shift+D` - Launch/Debug server
- `F5` - Start debugging
- `Ctrl+K Ctrl+W` - Close all terminals

## 🚨 Troubleshooting

### Python not found
- Install Python 3.8+ from https://python.org
- Add Python to PATH (check "Add Python to PATH" during installation)

### Port 5000 already in use
- Edit `.env` and change `PORT=5001`
- Or kill the process: `lsof -ti:5000 | xargs kill -9` (Mac/Linux)

### API Key issues
- Verify `ANTHROPIC_API_KEY` in `.env`
- Check key validity at https://console.anthropic.com
- Ensure you have API credits

### Database errors
```bash
rm portfolio.db
python create_db.py
```

## 📚 Features Overview

✅ **Portfolio Management** - Create and track multiple portfolios
✅ **Investment Tracking** - Track stocks, crypto, bonds, and more
✅ **AI Chat Assistant** - Claude-powered financial advisor
✅ **Revenue Analysis** - Comprehensive performance analysis
✅ **Risk Assessment** - Diversification and risk scoring
✅ **Recommendations** - AI-powered investment suggestions

## 🎯 Next Steps

1. **Explore the API** - Test all endpoints with curl or Postman
2. **Add Data** - Create users, portfolios, and investments
3. **Chat with AI** - Get investment advice from Claude
4. **Analyze** - Generate revenue reports and get recommendations

Happy investing! 📈
