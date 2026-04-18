from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)

# In-memory storage for testing
test_data = []

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/api/test', methods=['GET'])
def api_test():
    """Simple GET API endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'API is working!',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/submit', methods=['POST'])
def api_submit():
    """POST endpoint to receive data"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'}), 400
        
        # Store data
        test_data.append({
            'id': len(test_data) + 1,
            'data': data,
            'timestamp': datetime.now().isoformat()
        })
        
        return jsonify({
            'status': 'success',
            'message': 'Data received',
            'id': len(test_data)
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/data', methods=['GET'])
def api_get_data():
    """Retrieve stored data"""
    return jsonify({
        'status': 'success',
        'count': len(test_data),
        'data': test_data
    })

@app.route('/submit-form', methods=['POST'])
def submit_form():
    """Form submission endpoint"""
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    
    return render_template('result.html', 
                         name=name, 
                         email=email, 
                         message=message)

@app.route('/test-request')
def test_request():
    """Test page for AJAX requests"""
    return render_template('test_ajax.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)