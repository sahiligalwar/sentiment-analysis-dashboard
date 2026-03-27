# backend/app.py

from flask import Flask, request, jsonify
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from model.sentiment import (analyze_sentiment, 
                              analyze_csv, 
                              analyze_pdf)

app = Flask(__name__)

# ✅ Endpoint 1 - Analyze plain text
@app.route('/analyze/text', methods=['POST'])
def analyze_text():
    data = request.get_json()
    
    # Check if text was provided
    if not data or 'text' not in data:
        return jsonify({
            'error': 'No text provided'
        }), 400
    
    text = data['text']
    result = analyze_sentiment(text)
    return jsonify(result), 200


# ✅ Endpoint 2 - Analyze CSV file
@app.route('/analyze/csv', methods=['POST'])
def analyze_csv_file():
    # Check if file was uploaded
    if 'file' not in request.files:
        return jsonify({
            'error': 'No file provided'
        }), 400
    
    file = request.files['file']
    
    # Save file temporarily
    file_path = f"uploads/{file.filename}"
    file.save(file_path)
    
    # Analyze the file
    results = analyze_csv(file_path)
    
    return jsonify({
        'total': len(results),
        'results': results
    }), 200


# ✅ Endpoint 3 - Analyze PDF file
@app.route('/analyze/pdf', methods=['POST'])
def analyze_pdf_file():
    # Check if file was uploaded
    if 'file' not in request.files:
        return jsonify({
            'error': 'No file provided'
        }), 400
    
    file = request.files['file']
    
    # Save file temporarily
    file_path = f"uploads/{file.filename}"
    file.save(file_path)
    
    # Analyze the file
    results = analyze_pdf(file_path)
    
    return jsonify({
        'total': len(results),
        'results': results
    }), 200


# ✅ Health check endpoint
@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'running',
        'message': 'Sentiment Analysis API is live!'
    }), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)