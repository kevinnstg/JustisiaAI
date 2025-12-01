from flask import Flask, render_template, request, jsonify
import os
import pandas as pd
from model_engine import train_model, load_model, predict_article
from database import log_search, get_dictionary_term, get_all_dictionary

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload directory exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Load model on startup
model = load_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    global model
    data = request.json
    text = data.get('kronologi')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    if model is None:
        return jsonify({'error': 'Model not loaded. Please train the model first.'}), 500
    
    results = predict_article(text, model)
    
    # Log the search (using the top prediction)
    if results:
        top_result = results[0]
        log_search(text, top_result['pasal'], top_result['confidence'])
    else:
        log_search(text, "Unknown", 0.0)
        
    return jsonify({'results': results})

@app.route('/api/retrain', methods=['POST'])
def retrain():
    global model
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        success, msg = train_model(filepath)
        if success:
            model = load_model() # Reload model
            return jsonify({'message': 'Training successful', 'details': msg})
        else:
            return jsonify({'error': 'Training failed', 'details': msg}), 500

@app.route('/api/dictionary', methods=['GET'])
def dictionary():
    term = request.args.get('term')
    if term:
        definition = get_dictionary_term(term)
        return jsonify({'term': term, 'definition': definition})
    else:
        terms = get_all_dictionary()
        return jsonify([{'term': t[0], 'definition': t[1]} for t in terms])

if __name__ == '__main__':
    app.run(debug=True)
