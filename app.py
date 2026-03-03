from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np 

app = Flask(__name__)
model = joblib.load('student_model.pkl')

@app.route('/')
def home():
    return render_template('student.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    
    print(f"Data received from website: {data}")
    
    try:
        hours = float(data.get('hours', 0))
        attendance = float(data.get('attendance', 0))
        sleep = float(data.get('sleep', 7)) # default sleep
        prev_score = float(data.get('prev_score', 0))
        tutoring = float(data.get('tutoring', 0))
        physical = float(data.get('physical', 0))
        
        features = np.array([[hours, attendance, sleep, prev_score, tutoring, physical]])
        prediction = model.predict(features)
        
        return jsonify({'score': round(prediction[0], 2)})
    except Exception as e:
        print(f"Prediction Error: {e}")
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)

