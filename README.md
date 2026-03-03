# Student Performance Predictor

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-lightgrey.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-orange.svg)

## Overview
Student Performance Predictor is a web application that evaluates and predicts a student's likely performance score based on various lifestyle and academic factors. Powered by a Machine Learning model trained on student data, the application uses **Flask** for the backend architecture and provides a simple, responsive UI for users to input their details.

This project showcases the end-to-end integration of a Data Science pipeline into a functional web application, making it an excellent demonstration of applied Machine Learning.

## Features
- **Predictive Modeling:** Uses a trained Scikit-Learn model (`joblib`) to estimate student scores based on 6 core features:
  - Hours of Study
  - Attendance Percentage
  - Sleep Hours
  - Previous Scores
  - Tutoring Hours
  - Physical Activity
- **Intuitive Web Interface:** A user-friendly HTML/JS frontend that interacts with the backend asynchronously (AJAX).
- **RESTful Backend API:** A Flask-powered `/predict` endpoint that handles incoming JSON parameters and returns a real-time prediction.
- **Data Analysis & Training Notebook:** Includes the original Jupyter Notebook (`student.ipynb`) showcasing the exploratory data analysis and model training phases using `pandas` and `scikit-learn`.

## Project Structure
```text
.
├── app.py                            # Flask application and API endpoints
├── student_model.pkl                 # Serialized Machine Learning model
├── student.ipynb                     # Jupyter notebook for data exploration and model training
├── StudentPerformanceFactors.csv     # Dataset used for training
├── requirements.txt                  # Python dependencies
└── templates/
    └── student.html                  # Frontend web interface
```

## Getting Started

### Prerequisites
Make sure you have Python 3.8+ installed on your machine.

### Installation & Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/student-performance-predictor.git
   cd student-performance-predictor
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - On **Windows**:
     ```bash
     .venv\Scripts\activate
     ```
   - On **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```bash
   python app.py
   ```
   The Flask server will start locally. Open your browser and navigate to `http://127.0.0.1:5000/`.

## Technologies Used
- **Backend:** Python, Flask
- **Data Science / ML:** Pandas, NumPy, Scikit-Learn, Joblib
- **Frontend:** HTML, JavaScript
- **Development Tools:** Jupyter Notebook

## License
This project is open-source and available under the [MIT License](LICENSE).
