from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load('model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        city = request.form['city']
        bedrooms = int(request.form['bedrooms'])
        bathrooms = int(request.form['bathrooms'])
        area = float(request.form['area'])
        
        input_df = pd.DataFrame([[city, bedrooms, bathrooms, area]], columns=['city', 'bedrooms', 'bathrooms', 'area'])
        prediction = model.predict(input_df)[0]
        
        return jsonify({'price': round(prediction, 2)})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
