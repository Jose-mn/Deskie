#!/usr/bin/env python3
"""
MySQL Database Setup Script for Study Buddy AI
"""

import pymysql
import os
import sys

def create_database():
    """Create the study_buddy_ai database if it doesn't exist"""
    
    # Database configuration (without database name for initial connection)
    config = {
        'host': os.getenv('MYSQL_HOST', 'localhost'),
        'user': os.getenv('MYSQL_USER', 'root'),
        'password': os.getenv('MYSQL_PASSWORD', ''),
        'charset': 'utf8mb4'
    }
    
    try:
        print("🔌 Connecting to MySQL server...")
        conn = pymysql.connect(**config)
        cursor = conn.cursor()
        
        # Create database
        database_name = os.getenv('MYSQL_DATABASE', 'study_buddy_ai')
        print(f"📊 Creating database '{database_name}'...")
        
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        conn.commit()
        
        print(f"✅ Database '{database_name}' created successfully!")
        
        # Test connection to the new database
        cursor.execute(f"USE {database_name}")
        print(f"✅ Successfully connected to database '{database_name}'")
        
        cursor.close()
        conn.close()
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ MySQL Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_connection():
    """Test connection to the database"""
    try:
        print("\n🧪 Testing database connection...")
        
        # Add backend directory to path
        sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
        from database import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"✅ MySQL Version: {version[0]}")
            return True
            
    except Exception as e:
        print(f"❌ Connection test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🗄️  STUDY BUDDY AI - MYSQL DATABASE SETUP")
    print("=" * 50)
    
    # Create database
    if not create_database():
        print("\n❌ Database setup failed!")
        print("\n💡 Troubleshooting:")
        print("1. Make sure MySQL server is running")
        print("2. Check your MySQL credentials")
        print("3. Ensure you have CREATE DATABASE privileges")
        return
    
    # Test connection
    if not test_connection():
        print("\n❌ Connection test failed!")
        return
    
    print("\n🎉 MySQL setup completed successfully!")
    print("\n📝 Next steps:")
    print("1. Run the Flask app: python backend/app.py")
    print("2. The tables will be created automatically")
    print("3. Access the app at: http://localhost:5000")
    
    print("\n🔧 MySQL Configuration:")
    print(f"Host: {os.getenv('MYSQL_HOST', 'localhost')}")
    print(f"User: {os.getenv('MYSQL_USER', 'root')}")
    print(f"Database: {os.getenv('MYSQL_DATABASE', 'study_buddy_ai')}")

if __name__ == "__main__":
    main()
