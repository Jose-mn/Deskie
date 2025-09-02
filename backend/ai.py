from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
import os
import openai

ai_bp = Blueprint('ai', __name__)

# Initialize OpenAI client if API key is available
openai_client = None
if os.getenv('OPENAI_API_KEY'):
    openai_client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

@ai_bp.route('/chat', methods=['POST'])
@jwt_required()
def chat():
    """Handle AI chat requests"""
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({'error': 'Missing prompt'}), 400
        
        prompt = data['prompt'].strip()
        
        if not prompt:
            return jsonify({'error': 'Prompt cannot be empty'}), 400
        
        user_id = get_jwt_identity()
        
        # If OpenAI API key is available, use real AI
        if openai_client:
            try:
                response = openai_client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful study buddy AI assistant. Provide clear, educational, and supportive responses to help students with their learning."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    max_tokens=500,
                    temperature=0.7
                )
                
                ai_response = response.choices[0].message.content
                
            except Exception as e:
                # Fallback to mock response if OpenAI API fails
                ai_response = f"This is a sample AI answer for: '{prompt}'. (OpenAI API error: {str(e)})"
        else:
            # Mock response when no API key is available
            ai_response = f"This is a sample AI answer for: '{prompt}'. To get real AI responses, please set the OPENAI_API_KEY environment variable."
        
        return jsonify({
            'response': ai_response,
            'user_id': user_id,
            'prompt': prompt
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@ai_bp.route('/health', methods=['GET'])
def health():
    """Check AI service health"""
    return jsonify({
        'status': 'healthy',
        'openai_available': openai_client is not None
    }), 200
