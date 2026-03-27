# Investment Portfolio Manager AI Agent

A comprehensive AI-powered investment portfolio management system with chat capabilities and revenue analysis. This application provides portfolio tracking, AI-powered financial advice, and advanced revenue analysis using Claude AI.

## Features

✨ **Portfolio Management**
- Create and manage multiple investment portfolios
- Track stocks, cryptocurrencies, bonds, commodities, and other assets
- Real-time portfolio value calculations
- Profit/loss tracking and performance monitoring

🤖 **AI Assistant**
- Claude-powered AI chat for investment advice
- Portfolio analysis and recommendations
- Financial concept explanations
- Interactive conversation history
- Context-aware responses based on portfolio data

📊 **Revenue Analysis**
- Comprehensive portfolio performance analysis
- Diversification scoring (0-100)
- Risk assessment and volatility calculation
- Investment performance comparison
- Automated recommendations for optimization
- Historical analysis tracking

## Technology Stack

- **Backend**: Flask REST API
- **Database**: SQLAlchemy ORM (SQLite default, PostgreSQL compatible)
- **AI Integration**: Anthropic Claude API
- **API Documentation**: RESTful endpoints with CORS support
- **Authentication**: User management system

## Project Structure

```
investment-portfolio-manager/
├── app.py                    # Main Flask application
├── config.py                 # Configuration management
├── create_db.py              # Database initialization
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variables template
├── models/
│   └── __init__.py           # Database models (User, Portfolio, Investment, etc.)
├── routes/
│   ├── users_routes.py       # User management endpoints
│   ├── portfolio_routes.py   # Portfolio CRUD operations
│   ├── investment_routes.py  # Investment tracking endpoints
│   ├── analysis_routes.py    # Revenue analysis endpoints
│   └── chat_routes.py        # AI chat endpoints
├── services/
│   ├── portfolio_service.py  # Portfolio business logic
│   ├── investment_service.py # Investment operations
│   └── revenue_service.py    # Revenue analysis logic
├── ai_agent/
│   ├── portfolio_agent.py    # AI agent implementation
│   └── __init__.py
└── tests/
    └── [test files]          # Unit tests (future)
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Anthropic API key (get from https://console.anthropic.com)

### Installation

1. **Clone or Extract the Project**
```bash
cd "c:\Users\User\3D Objects\inverstement portfolio manager"
```

2. **Create Virtual Environment (Recommended)**
```bash
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup Environment Variables**
```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your Anthropic API key:
# ANTHROPIC_API_KEY=your_key_here
# Other variables are optional with sensible defaults
```

5. **Initialize Database**
```bash
python create_db.py
```

6. **Start the Server**
```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### Users Management
- `POST /api/users/` - Create new user
- `GET /api/users/<user_id>` - Get user profile
- `PUT /api/users/<user_id>` - Update user profile
- `DELETE /api/users/<user_id>` - Delete user account

### Portfolio Management
- `POST /api/portfolios/` - Create new portfolio
- `GET /api/portfolios/<portfolio_id>` - Get portfolio details
- `GET /api/portfolios/user/<user_id>` - Get user's portfolios
- `PUT /api/portfolios/<portfolio_id>` - Update portfolio
- `DELETE /api/portfolios/<portfolio_id>` - Delete portfolio

### Investment Management
- `POST /api/investments/` - Add investment to portfolio
- `GET /api/investments/portfolio/<portfolio_id>` - Get portfolio investments
- `GET /api/investments/<investment_id>` - Get investment details
- `PUT /api/investments/<investment_id>/price` - Update investment price
- `DELETE /api/investments/<investment_id>` - Remove investment
- `POST /api/investments/transactions` - Record transaction
- `GET /api/investments/portfolio/<portfolio_id>/transactions` - Get portfolio transactions

### Revenue Analysis
- `POST /api/analysis/portfolio/<portfolio_id>` - Perform portfolio analysis
- `GET /api/analysis/portfolio/<portfolio_id>/latest` - Get latest analysis
- `GET /api/analysis/portfolio/<portfolio_id>/history` - Get analysis history
- `GET /api/analysis/portfolio/<portfolio_id>/summary` - Get comprehensive summary

### AI Chat
- `POST /api/chat/message` - Send message to AI assistant
- `POST /api/chat/analyze` - Get AI portfolio analysis
- `GET /api/chat/history/<user_id>` - Get conversation history
- `DELETE /api/chat/clear/<user_id>` - Clear chat history

## Usage Examples

### 1. Create a User
```bash
curl -X POST http://localhost:5000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_investor",
    "email": "john@example.com"
  }'
```

### 2. Create a Portfolio
```bash
curl -X POST http://localhost:5000/api/portfolios/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "name": "My Investment Portfolio",
    "description": "Long-term investment strategy",
    "initial_investment": 10000
  }'
```

### 3. Add an Investment
```bash
curl -X POST http://localhost:5000/api/investments/ \
  -H "Content-Type: application/json" \
  -d '{
    "portfolio_id": 1,
    "symbol": "AAPL",
    "name": "Apple Inc.",
    "asset_type": "stock",
    "quantity": 10,
    "purchase_price": 150.50,
    "purchase_date": "2024-01-15T00:00:00"
  }'
```

### 4. Chat with AI Assistant
```bash
curl -X POST http://localhost:5000/api/chat/message \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "Should I invest more in tech stocks?",
    "portfolio_id": 1
  }'
```

### 5. Analyze Portfolio
```bash
curl -X POST http://localhost:5000/api/analysis/portfolio/1 \
  -H "Content-Type: application/json" \
  -d '{
    "analysis_type": "monthly"
  }'
```

## Configuration

Edit `.env` file to customize:

```env
# AI Model Settings
ANTHROPIC_API_KEY=your_api_key
AI_MODEL=claude-3-5-sonnet-20241022
AI_TEMPERATURE=0.7

# Database
DATABASE_URL=sqlite:///portfolio.db

# Server
HOST=0.0.0.0
PORT=5000
DEBUG=True

# Security
SECRET_KEY=your_secret_key
```

## Database Models

### User
- User account management
- Username and email storage
- Associated portfolios and chat history

### Portfolio
- Portfolio name and description
- Total value calculation
- Initial investment tracking
- Associated investments and transactions

### Investment
- Stock ticker/crypto symbol
- Asset type classification
- Quantity and pricing
- Current value calculations
- Profit/loss tracking

### Transaction
- Buy/sell/dividend records
- Transaction history
- Associated with investments

### ChatMessage
- User and assistant messages
- Conversation history
- Portfolio context storage

### RevenueAnalysis
- Performance analysis results
- Risk assessment
- Recommendations
- Historical tracking

## AI Agent Capabilities

The Claude-powered AI agent can:

- **Analyze** portfolio composition and performance
- **Recommend** rebalancing strategies
- **Assess** diversification and risk levels
- **Explain** financial concepts and strategies
- **Suggest** investment opportunities
- **Track** conversation context with portfolio data
- **Provide** personalized advice based on holdings

## Development

### Run Tests (Future)
```bash
pytest tests/
```

### Database Reset
```bash
# Delete portfolio.db file and recreate
python create_db.py
```

### API Documentation
Visit `http://localhost:5000/` for endpoint information

## Troubleshooting

### Port Already in Use
```bash
# Change PORT in .env file or run with different port
python app.py --port 5001
```

### Database Errors
```bash
# Reinitialize database
rm portfolio.db
python create_db.py
```

### API Key Issues
- Verify `ANTHROPIC_API_KEY` in `.env`
- Check API key validity at https://console.anthropic.com
- Ensure key has proper permissions

## Performance Considerations

- Portfolio calculations are cached and updated on demand
- Analysis results are stored for historical comparison
- Chat history is stored for context continuity
- Database indexes optimize query performance

## Future Enhancements

- Real-time price data integration
- Advanced technical analysis
- Portfolio optimization algorithms
- Mobile app integration
- Multi-language support
- Advanced risk models
- Tax loss harvesting recommendations
- Backtesting capabilities

## License

This project is provided as-is for investment portfolio management purposes.

## Support

For issues or questions:
1. Check the API endpoints documentation
2. Review error messages in server logs
3. Ensure all dependencies are installed
4. Verify environment variables are set correctly

## Contributing

Feel free to extend and modify:
- Add more AI capabilities
- Integrate real-time market data
- Create frontend interface
- Add authentication system
- Implement WebSocket for real-time updates

---

**Happy investing!** 📈
