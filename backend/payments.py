from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
import requests
import os
import uuid
from database import create_transaction, update_transaction_status, get_transaction_by_id

payments_bp = Blueprint('payments', __name__)

# IntaSend API configuration
INTASEND_API_URL = "https://api.intasend.com"
INTASEND_PUBLIC_KEY = os.getenv('INTASEND_PUBLIC_KEY', 'your_public_key_here')
INTASEND_SECRET_KEY = os.getenv('INTASEND_SECRET_KEY', 'your_secret_key_here')

@payments_bp.route('/pay', methods=['POST'])
@jwt_required()
def create_payment():
    """Create a payment checkout link"""
    try:
        data = request.get_json()
        amount = data.get('amount', 10.0)  # Default $10
        currency = data.get('currency', 'USD')
        
        user_id = get_jwt_identity()
        
        # Generate unique transaction ID
        transaction_id = str(uuid.uuid4())
        
        # Create transaction record in database
        create_transaction(user_id, transaction_id, amount, currency)
        
        # For demo purposes, we'll create a mock checkout link
        # In production, you would call IntaSend API here
        checkout_url = f"https://checkout.intasend.com/pay/{transaction_id}"
        
        # Mock IntaSend API call (replace with real implementation)
        payment_data = {
            "public_key": INTASEND_PUBLIC_KEY,
            "amount": amount,
            "currency": currency,
            "transaction_reference": transaction_id,
            "redirect_url": "http://localhost:5000/payment_success",
            "cancel_url": "http://localhost:5000/payment_cancel"
        }
        
        # In production, make actual API call:
        # response = requests.post(
        #     f"{INTASEND_API_URL}/api/v1/checkout/",
        #     headers={
        #         "Authorization": f"Bearer {INTASEND_SECRET_KEY}",
        #         "Content-Type": "application/json"
        #     },
        #     json=payment_data
        # )
        
        return jsonify({
            'checkout_url': checkout_url,
            'transaction_id': transaction_id,
            'amount': amount,
            'currency': currency,
            'message': 'Payment link created successfully'
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to create payment'}), 500

@payments_bp.route('/payment_callback', methods=['POST'])
def payment_callback():
    """Handle IntaSend payment webhook"""
    try:
        data = request.get_json()
        
        # Extract payment information from webhook
        transaction_id = data.get('transaction_reference')
        status = data.get('status')
        amount = data.get('amount')
        
        if not transaction_id:
            return jsonify({'error': 'Missing transaction reference'}), 400
        
        # Update transaction status in database
        update_transaction_status(transaction_id, status)
        
        return jsonify({
            'message': 'Payment callback processed successfully',
            'transaction_id': transaction_id,
            'status': status
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to process payment callback'}), 500

@payments_bp.route('/payment_status/<transaction_id>', methods=['GET'])
@jwt_required()
def get_payment_status(transaction_id):
    """Get payment status for a transaction"""
    try:
        user_id = get_jwt_identity()
        
        transaction = get_transaction_by_id(transaction_id)
        
        if not transaction:
            return jsonify({'error': 'Transaction not found'}), 404
        
        # Verify transaction belongs to current user
        if transaction['user_id'] != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        return jsonify({
            'transaction_id': transaction['transaction_id'],
            'amount': transaction['amount'],
            'currency': transaction['currency'],
            'status': transaction['status'],
            'created_at': transaction['created_at']
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@payments_bp.route('/payment_success', methods=['GET'])
def payment_success():
    """Handle successful payment redirect"""
    return jsonify({
        'message': 'Payment completed successfully!',
        'redirect_url': '/frontend/payments.html'
    }), 200

@payments_bp.route('/payment_cancel', methods=['GET'])
def payment_cancel():
    """Handle cancelled payment redirect"""
    return jsonify({
        'message': 'Payment was cancelled',
        'redirect_url': '/frontend/payments.html'
    }), 200
