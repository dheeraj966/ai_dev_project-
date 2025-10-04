from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import os
import time
from datetime import datetime
from config import config
from dotenv import load_dotenv
from models import get_model_manager

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='.')
app.config.from_object(config['default'])

CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Initialize model manager
model_manager = get_model_manager()

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/index.html')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/test', methods=['POST'])
def test_api():
    """Generic API endpoint for testing different AI models"""
    try:
        data = request.json
        
        # Extract prompt and any other relevant data
        prompt = data.get('prompt', '')
        model_type = data.get('model_type', 'mock')
        parameters = data.get('parameters', {})
        
        if not prompt:
            return jsonify({
                "success": False,
                "error": "Prompt is required."
            }), 400

        # Process with the model manager
        result = model_manager.process_request(model_type, prompt, parameters)
        
        return jsonify(result)

    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# Specific endpoints for different model types
@app.route('/api/general/test', methods=['POST'])
def general_api():
    """API endpoint for general model integration"""
    try:
        data = request.json
        prompt = data.get('prompt', '')
        parameters = data.get('parameters', {})
        
        if not prompt:
            return jsonify({
                "success": False,
                "error": "Prompt is required."
            }), 400

        result = model_manager.process_request('general', prompt, parameters)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/grok/test', methods=['POST'])
def grok_api():
    """API endpoint for Grok model integration"""
    try:
        # Check if request contains files (multipart form data)
        if request.content_type and 'multipart/form-data' in request.content_type:
            if 'file' not in request.files or request.files['file'].filename == '':
                return jsonify({
                    "success": False,
                    "error": "File is required for this endpoint."
                }), 400
            
            file = request.files['file']
            
            # Save file and get URL
            filename = f"{int(time.time())}_{file.filename}"
            file_path = os.path.join('uploads', filename)
            os.makedirs('uploads', exist_ok=True)
            file.save(file_path)
            
            # Create public URL
            file_url = f"http://localhost:3000/uploads/{filename}"
            
            # Get prompt from form data
            prompt = request.form.get('prompt', 'Analyze this file.')
            parameters_str = request.form.get('parameters', '{}')
            
            try:
                import json
                parameters = json.loads(parameters_str) if parameters_str else {}
            except:
                parameters = {}
        
            # Process with Grok API
            result = model_manager.process_request_with_file('grok', prompt, file_url, parameters)
            return jsonify(result)
        else:
            # Handle normal JSON request
            data = request.json
            prompt = data.get('prompt', '')
            parameters = data.get('parameters', {})
            
            if not prompt:
                return jsonify({
                    "success": False,
                    "error": "Prompt is required."
                }), 400

            result = model_manager.process_request('grok', prompt, parameters)
            return jsonify(result)
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Endpoint to upload files for use with AI models"""
    try:
        if 'file' not in request.files:
            return jsonify({
                "success": False,
                "error": "No file provided"
            }), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({
                "success": False,
                "error": "No file selected"
            }), 400
        
        # Create uploads directory if it doesn't exist
        upload_dir = 'uploads'
        os.makedirs(upload_dir, exist_ok=True)
        
        # Save the file
        filename = f"{int(time.time())}_{file.filename}"
        file_path = os.path.join(upload_dir, filename)
        file.save(file_path)
        
        # Create a public URL for the uploaded file
        file_url = f"http://localhost:3000/uploads/{filename}"
        
        return jsonify({
            "success": True,
            "file_url": file_url,
            "filename": filename
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory('uploads', filename)

@app.route('/api/gpt/test', methods=['POST'])
def gpt_api():
    """API endpoint specifically for GPT model"""
    try:
        data = request.json
        prompt = data.get('prompt', '')
        parameters = data.get('parameters', {})
        
        if not prompt:
            return jsonify({
                "success": False,
                "error": "Prompt is required."
            }), 400

        result = model_manager.process_request('gpt', prompt, parameters)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/custom/test', methods=['POST'])
def custom_api():
    """API endpoint specifically for custom model"""
    try:
        data = request.json
        prompt = data.get('prompt', '')
        parameters = data.get('parameters', {})
        
        if not prompt:
            return jsonify({
                "success": False,
                "error": "Prompt is required."
            }), 400

        result = model_manager.process_request('custom', prompt, parameters)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/models', methods=['GET'])
def list_models():
    """List available models"""
    try:
        models = model_manager.list_models()
        return jsonify({
            "success": True,
            "models": models
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@socketio.on('connect')
def handle_connect():
    print(f'Client connected: {request.sid}')
    emit('connected', {
        'data': 'Connected to AI API server', 
        'id': request.sid,
        'model_types': model_manager.list_models()
    })

@socketio.on('disconnect')
def handle_disconnect():
    print(f'Client disconnected: {request.sid}')

@socketio.on('test_request')
def handle_test_request(data):
    """Handle real-time test requests via WebSocket"""
    try:
        prompt = data.get('prompt', '')
        model_type = data.get('model_type', 'mock')
        parameters = data.get('parameters', {})
        
        if not prompt:
            emit('error', {'error': 'Prompt is required'})
            return

        # Process with the model manager
        result = model_manager.process_request(model_type, prompt, parameters)
        
        # Send response back to client
        emit('response', result)
        
    except Exception as e:
        error_data = {
            "success": False,
            "error": str(e)
        }
        emit('error', error_data)

@socketio.on('ping')
def handle_ping():
    """Simple ping to test connection"""
    emit('pong', {'message': 'Server is alive'})

# Health check endpoint
@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "available_models": model_manager.list_models(),
        "timestamp": datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Run the Flask app with SocketIO
    port = int(os.environ.get('PORT', 5002))
    print(f"Starting server on port {port}")
    print(f"Available models: {list(model_manager.list_models().keys())}")
    socketio.run(app, host='0.0.0.0', port=port, debug=True, allow_unsafe_werkzeug=True)