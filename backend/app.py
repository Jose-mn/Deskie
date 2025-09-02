from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import os
from database import init_db
from auth import auth_bp
from ai import ai_bp
from payments import payments_bp

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    
    # Configuration
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = False  # Tokens don't expire for demo
    
    # Initialize extensions
    CORS(app, origins=['http://localhost:3000', 'http://127.0.0.1:3000', 'file://'])
    jwt = JWTManager(app)
    
    # Initialize database
    init_db()
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(ai_bp, url_prefix='/api/ai')
    app.register_blueprint(payments_bp, url_prefix='/api/payments')
    
    # Serve frontend files
    @app.route('/')
    def index():
        return send_from_directory('../frontend', 'index.html')
    
    @app.route('/<path:filename>')
    def serve_frontend(filename):
        return send_from_directory('../frontend', filename)
    
    # Health check endpoint
    @app.route('/api/health')
    def health():
        return {
            'status': 'healthy',
            'message': 'Study Buddy AI API is running'
        }
    
    # Admin endpoint to view users (for development)
    @app.route('/api/admin/users')
    def admin_users():
        from database import get_all_users
        users = get_all_users()
        
        return {
            'users': users,
            'total_users': len(users)
        }
    
    # Admin endpoint to view transactions
    @app.route('/api/admin/transactions')
    def admin_transactions():
        from database import get_all_transactions
        transactions = get_all_transactions()
        
        return {
            'transactions': transactions,
            'total_transactions': len(transactions)
        }
    
    return app

if __name__ == '__main__':
    app = create_app()
    print("Starting Study Buddy AI server...")
    print("Frontend available at: http://localhost:5000")
    print("API endpoints available at: http://localhost:5000/api/")
    print("Admin endpoints:")
    print("  - View users: http://localhost:5000/api/admin/users")
    print("  - View transactions: http://localhost:5000/api/admin/transactions")
    app.run(debug=True, host='0.0.0.0', port=5000)