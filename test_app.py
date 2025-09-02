#!/usr/bin/env python3
"""
Simple test script to verify the Study Buddy AI application
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_health_endpoint():
    """Test the health endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        if response.status_code == 200:
            print("✅ Health endpoint working")
            return True
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the Flask app is running.")
        return False

def test_signup():
    """Test user signup"""
    try:
        data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpass123"
        }
        response = requests.post(f"{BASE_URL}/api/auth/signup", json=data)
        if response.status_code == 201:
            print("✅ User signup working")
            return True
        else:
            print(f"❌ User signup failed: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ Signup test error: {e}")
        return False

def test_login():
    """Test user login"""
    try:
        data = {
            "username": "testuser",
            "password": "testpass123"
        }
        response = requests.post(f"{BASE_URL}/api/auth/login", json=data)
        if response.status_code == 200:
            print("✅ User login working")
            token_data = response.json()
            return token_data.get('access_token')
        else:
            print(f"❌ User login failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ Login test error: {e}")
        return None

def test_ai_chat(token):
    """Test AI chat functionality"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        data = {"prompt": "What is 2+2?"}
        response = requests.post(f"{BASE_URL}/api/ai/chat", json=data, headers=headers)
        if response.status_code == 200:
            print("✅ AI chat working")
            return True
        else:
            print(f"❌ AI chat failed: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ AI chat test error: {e}")
        return False

def test_payment(token):
    """Test payment functionality"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        data = {"amount": 10.0, "currency": "USD"}
        response = requests.post(f"{BASE_URL}/api/payments/pay", json=data, headers=headers)
        if response.status_code == 200:
            print("✅ Payment endpoint working")
            return True
        else:
            print(f"❌ Payment failed: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ Payment test error: {e}")
        return False

def test_admin_endpoints():
    """Test admin endpoints"""
    try:
        # Test users endpoint
        response = requests.get(f"{BASE_URL}/api/admin/users")
        if response.status_code == 200:
            print("✅ Admin users endpoint working")
        else:
            print(f"❌ Admin users endpoint failed: {response.status_code}")
        
        # Test transactions endpoint
        response = requests.get(f"{BASE_URL}/api/admin/transactions")
        if response.status_code == 200:
            print("✅ Admin transactions endpoint working")
        else:
            print(f"❌ Admin transactions endpoint failed: {response.status_code}")
            
        return True
    except Exception as e:
        print(f"❌ Admin endpoints test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Study Buddy AI Application")
    print("=" * 50)
    
    # Wait a moment for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(2)
    
    # Test health endpoint
    if not test_health_endpoint():
        print("\n❌ Server is not running. Please start the Flask app first:")
        print("   cd backend && python app.py")
        return
    
    print("\n📝 Testing API endpoints...")
    
    # Test signup
    test_signup()
    
    # Test login
    token = test_login()
    if not token:
        print("❌ Cannot continue tests without authentication token")
        return
    
    # Test AI chat
    test_ai_chat(token)
    
    # Test payment
    test_payment(token)
    
    # Test admin endpoints
    test_admin_endpoints()
    
    print("\n🎉 Testing completed!")
    print("\n📱 You can now access the web interface at:")
    print(f"   {BASE_URL}")
    print("\n🔑 Test credentials:")
    print("   Username: testuser")
    print("   Password: testpass123")
    print("\n👨‍💼 Admin endpoints:")
    print("   Users: http://localhost:5000/api/admin/users")
    print("   Transactions: http://localhost:5000/api/admin/transactions")

if __name__ == "__main__":
    main()
