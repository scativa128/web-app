from flask import Flask, render_template, request, jsonify, session
import json
import os
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # Secure session key

# File to store messages (acts as a simple database)
MESSAGES_FILE = 'messages.json'

# Initialize messages file if it doesn't exist
if not os.path.exists(MESSAGES_FILE):
    with open(MESSAGES_FILE, 'w') as f:
        json.dump([], f)

@app.route('/')
def home():
    """Serve the main portfolio page"""
    return render_template('index.html')

@app.route('/api/contact', methods=['POST'])
def handle_contact():
    """Handle contact form submissions"""
    try:
        # Get form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        
        # Validate input
        if not name or not email or not message:
            return jsonify({
                'status': 'error',
                'message': 'All fields are required!'
            }), 400
        
        if '@' not in email or '.' not in email:
            return jsonify({
                'status': 'error',
                'message': 'Please enter a valid email address!'
            }), 400
        
        # Save message to file (our simple database)
        new_message = {
            'id': len(open(MESSAGES_FILE).readlines()) + 1,
            'name': name,
            'email': email,
            'message': message,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'ip': request.remote_addr
        }
        
        # Read existing messages
        with open(MESSAGES_FILE, 'r') as f:
            messages = json.load(f)
        
        # Add new message
        messages.append(new_message)
        
        # Save back to file
        with open(MESSAGES_FILE, 'w') as f:
            json.dump(messages, f, indent=2)
        
        return jsonify({
            'status': 'success',
            'message': f'Thank you {name}! Your message has been received. I\'ll get back to you soon.'
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': 'Something went wrong. Please try again later.'
        }), 500

@app.route('/api/messages', methods=['GET'])
def view_messages():
    """View all messages (protected by session)"""
    # Simple authentication - check for admin session
    if session.get('is_admin'):
        with open(MESSAGES_FILE, 'r') as f:
            messages = json.load(f)
        return jsonify(messages)
    else:
        return jsonify({
            'status': 'error',
            'message': 'Unauthorized. Please login first.'
        }), 401

@app.route('/admin/login', methods=['POST'])
def admin_login():
    """Simple admin login"""
    password = request.form.get('password', '').strip()
    
    # Change this password to something secure!
    if password == 'admin123':
        session['is_admin'] = True
        return jsonify({
            'status': 'success',
            'message': 'Logged in successfully!'
        })
    else:
        return jsonify({
            'status': 'error',
            'message': 'Invalid password!'
        }), 401

@app.route('/admin/logout', methods=['POST'])
def admin_logout():
    """Logout admin"""
    session.pop('is_admin', None)
    return jsonify({
        'status': 'success',
        'message': 'Logged out successfully!'
    })

@app.route('/admin/dashboard')
def admin_dashboard():
    """Admin dashboard to view messages"""
    if not session.get('is_admin'):
        return jsonify({
            'status': 'error',
            'message': 'Please login first.'
        }), 401
    
    with open(MESSAGES_FILE, 'r') as f:
        messages = json.load(f)
    
    return jsonify({
        'total_messages': len(messages),
        'messages': messages
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)