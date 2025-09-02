import pymysql
import os
from werkzeug.security import generate_password_hash, check_password_hash
from contextlib import contextmanager

# MySQL Database Configuration
DB_CONFIG = {
    'host': os.getenv('MYSQL_HOST', 'localhost'),
    'user': os.getenv('MYSQL_USER', 'root'),
    'password': os.getenv('MYSQL_PASSWORD', ''),
    'database': os.getenv('MYSQL_DATABASE', 'study_buddy_ai'),
    'charset': 'utf8mb4',
    'autocommit': True
}

@contextmanager
def get_db_connection():
    """Get MySQL database connection with context manager"""
    conn = None
    try:
        conn = pymysql.connect(**DB_CONFIG)
        yield conn
    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn:
            conn.close()

def init_db():
    """Initialize the database with required tables"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Create users table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
            ''')
            
            # Create transactions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    transaction_id VARCHAR(100) UNIQUE NOT NULL,
                    amount DECIMAL(10,2) NOT NULL,
                    currency VARCHAR(3) DEFAULT 'USD',
                    status VARCHAR(20) DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
            ''')
            
            conn.commit()
            print("✅ Database tables initialized successfully!")
            
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        raise e

def create_user(username, email, password):
    """Create a new user"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            password_hash = generate_password_hash(password)
            cursor.execute(
                'INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)',
                (username, email, password_hash)
            )
            user_id = cursor.lastrowid
            return user_id
            
    except pymysql.IntegrityError:
        return None
    except Exception as e:
        print(f"Error creating user: {e}")
        return None

def get_user_by_username(username):
    """Get user by username"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute('SELECT * FROM users WHERE username = %s', (username,))
            user = cursor.fetchone()
            return user
            
    except Exception as e:
        print(f"Error getting user by username: {e}")
        return None

def get_user_by_id(user_id):
    """Get user by ID"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute('SELECT * FROM users WHERE id = %s', (user_id,))
            user = cursor.fetchone()
            return user
            
    except Exception as e:
        print(f"Error getting user by ID: {e}")
        return None

def verify_password(user, password):
    """Verify user password"""
    if not user:
        return False
    return check_password_hash(user['password_hash'], password)

def create_transaction(user_id, transaction_id, amount, currency='USD'):
    """Create a new transaction record"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute(
                'INSERT INTO transactions (user_id, transaction_id, amount, currency) VALUES (%s, %s, %s, %s)',
                (user_id, transaction_id, amount, currency)
            )
            return cursor.lastrowid
            
    except pymysql.IntegrityError:
        return None
    except Exception as e:
        print(f"Error creating transaction: {e}")
        return None

def update_transaction_status(transaction_id, status):
    """Update transaction status"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute(
                'UPDATE transactions SET status = %s WHERE transaction_id = %s',
                (status, transaction_id)
            )
            return cursor.rowcount > 0
            
    except Exception as e:
        print(f"Error updating transaction status: {e}")
        return False

def get_transaction_by_id(transaction_id):
    """Get transaction by ID"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute('SELECT * FROM transactions WHERE transaction_id = %s', (transaction_id,))
            transaction = cursor.fetchone()
            return transaction
            
    except Exception as e:
        print(f"Error getting transaction by ID: {e}")
        return None

def get_all_users():
    """Get all users (for admin purposes)"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute('SELECT id, username, email, created_at FROM users ORDER BY created_at DESC')
            users = cursor.fetchall()
            return users
            
    except Exception as e:
        print(f"Error getting all users: {e}")
        return []

def get_all_transactions():
    """Get all transactions with user info (for admin purposes)"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            
            cursor.execute('''
                SELECT t.id, t.transaction_id, t.amount, t.currency, t.status, t.created_at,
                       u.username, u.email
                FROM transactions t
                JOIN users u ON t.user_id = u.id
                ORDER BY t.created_at DESC
            ''')
            transactions = cursor.fetchall()
            return transactions
            
    except Exception as e:
        print(f"Error getting all transactions: {e}")
        return []