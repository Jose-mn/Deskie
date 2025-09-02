#!/usr/bin/env python3
"""
Simple script to view MySQL database contents
"""

import sys
import os

# Add backend directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from database import get_all_users, get_all_transactions

def view_users():
    """View all users in the database"""
    print("👥 REGISTERED USERS")
    print("=" * 50)
    
    users = get_all_users()
    
    if not users:
        print("No users found in database.")
        return
    
    for user in users:
        print(f"ID: {user['id']}")
        print(f"Username: {user['username']}")
        print(f"Email: {user['email']}")
        print(f"Created: {user['created_at']}")
        print("-" * 30)
    
    print(f"\nTotal users: {len(users)}")

def view_transactions():
    """View all transactions in the database"""
    print("\n💳 TRANSACTIONS")
    print("=" * 50)
    
    transactions = get_all_transactions()
    
    if not transactions:
        print("No transactions found in database.")
        return
    
    for transaction in transactions:
        print(f"Transaction ID: {transaction['transaction_id']}")
        print(f"User: {transaction['username']} ({transaction['email']})")
        print(f"Amount: {transaction['amount']} {transaction['currency']}")
        print(f"Status: {transaction['status']}")
        print(f"Created: {transaction['created_at']}")
        print("-" * 30)
    
    print(f"\nTotal transactions: {len(transactions)}")

def main():
    """Main function"""
    print("🗄️  STUDY BUDDY AI MYSQL DATABASE VIEWER")
    print("=" * 50)
    
    try:
        view_users()
        view_transactions()
        
        print("\n✅ Database viewing completed!")
        print("\n💡 Tips:")
        print("- Use the web interface: http://localhost:5000/api/admin/users")
        print("- Or run this script anytime to see the data")
        print("- Make sure MySQL is running and the database is configured")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure:")
        print("1. MySQL server is running")
        print("2. Database 'study_buddy_ai' exists")
        print("3. MySQL credentials are correct")
        print("4. Flask app has been run to create tables")

if __name__ == "__main__":
    main()
