from flask import Flask, request, jsonify
from ml.predictor import MLPredictor
from ml.trainer import MLTrainer
import json
import os

app = Flask(__name__)

# Initialize Predictor
# We initialize it lazy or globally? Globally is fine.
try:
    predictor = MLPredictor()
except Exception as e:
    print(f"Warning: Could not initialize predictor: {e}")
    predictor = None

@app.route('/', methods=['GET'])
def index():
    return "Smart BMN ML Service is Running", 200

@app.route('/predict', methods=['POST'])
def predict():
    if not predictor:
        return jsonify({'error': 'Predictor not initialized'}), 500
        
    data = request.json
    try:
        prediction = predictor.predict(data)
        # Ensure prediction is JSON serializable (float)
        if hasattr(prediction, 'item'):
             prediction = prediction.item()
        return jsonify({'prediction': prediction})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/train', methods=['POST'])
def train():
    data = request.json
    # Convert data (list of dicts) to DataFrame
    import pandas as pd
    try:
        df = pd.DataFrame(data)
        trainer = MLTrainer()
        results = trainer.train_all(df=df)
        
        # Reload predictor after training
        global predictor
        predictor = MLPredictor()
        
        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/metrics', methods=['GET'])
def metrics():
    try:
        # Path assumes we are running from ml_service root
        with open('ml/saved_models/best_model.json', 'r') as f:
            content = json.load(f)
        return jsonify(content)
    except FileNotFoundError:
        return jsonify({})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Run on port 5001 to avoid conflict with backend
    app.run(host='0.0.0.0', port=5001)
