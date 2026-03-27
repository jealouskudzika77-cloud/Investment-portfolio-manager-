from app import create_app
from models import db

def create_database():
    """Create database tables"""
    app = create_app()
    
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("Database created successfully!")
        print("Tables created:")
        print("  - users")
        print("  - portfolios")
        print("  - investments")
        print("  - transactions")
        print("  - chat_messages")
        print("  - revenue_analysis")
        print("\nDatabase is ready to use!")

if __name__ == '__main__':
    create_database()
