from flask import Flask, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv

from config import config
from models import db
from routes import users_bp, portfolio_bp, investment_bp, analysis_bp, chat_bp

# Load environment variables
load_dotenv()

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(users_bp)
    app.register_blueprint(portfolio_bp)
    app.register_blueprint(investment_bp)
    app.register_blueprint(analysis_bp)
    app.register_blueprint(chat_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({'error': 'Internal server error'}), 500
    
    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({'status': 'healthy', 'message': 'Portfolio Manager API is running'}), 200
    
    # Welcome endpoint
    @app.route('/', methods=['GET'])
    def welcome():
        return jsonify({
            'message': 'Welcome to Investment Portfolio Manager AI Agent',
            'version': '1.0.0',
            'endpoints': {
                'users': '/api/users',
                'portfolios': '/api/portfolios',
                'investments': '/api/investments',
                'analysis': '/api/analysis',
                'chat': '/api/chat'
            }
        }), 200
    
    # Create app context for database operations
    with app.app_context():
        return app

if __name__ == '__main__':
    app = create_app(os.getenv('FLASK_ENV', 'development'))
    
    host = app.config.get('HOST', '0.0.0.0')
    port = app.config.get('PORT', 5000)
    debug = app.config.get('DEBUG', False)
    
    print(f"Starting Investment Portfolio Manager AI Agent...")
    print(f"Server running at http://{host}:{port}")
    print(f"Debug mode: {debug}")
    
    app.run(host=host, port=port, debug=debug)
