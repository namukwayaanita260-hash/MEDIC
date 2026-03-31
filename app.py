
# 1. IMPORTS (Always at the top)
from flask import Flask, render_template, request
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

# 2. GLOBAL VARIABLES & CONFIGURATION
# Define these here so they are available to all your functions
data_source = {
    "fever": [1, 1, 0],
    "disease": ["Malaria", "Flu", "Healthy"]
}

# 3. FUNCTIONS
def train_my_model():
    # This is a local variable; it only lives inside this function
    local_model = "DecisionTree" 
    print(f"Using {local_model}")
    # You would put your model training logic here...
    return "Model Trained!"

# 4. APP ROUTES & LOGIC
app = Flask(__name__)

@app.route('/')
def home():
    # You can access 'data_source' here because it is global
    print(data_source["fever"]) 
    return "Hello!"

if __name__ == '__main__':
    app.run()
app = Flask(__name__)

# 1. Setup Data & Model
data = {
    "fever": [1, 1, 0, 0, 1, 0],
    "cough": [1, 1, 0, 0, 0, 0],
    "headache": [1, 0, 1, 0, 1, 0],
    "fatigue": [1, 1, 0, 1, 1, 0],
    "nausea": [0, 0, 1, 0, 1, 0],
    "disease": ["Malaria", "Flu", "Migraine", "Stress", "Food Poisoning", "Healthy"]
}

df = pd.DataFrame(data)
X = df[["fever", "cough", "headache", "fatigue", "nausea"]]
y = df["disease"]

model = DecisionTreeClassifier()
model.fit(X, y)

services = {
    "Malaria": "Visit a malaria treatment center.",
    "Flu": "Consult a general physician.",
    "Migraine": "Consult a neurologist.",
    "Stress": "Visit a mental health counselor.",
    "Food Poisoning": "Visit a hospital or clinic.",
    "Healthy": "No major illness detected."
}

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    recommendation = None
    confidence = None

    if request.method == 'POST':
        # Get values from form (1 if checked, 0 if not)
        symptoms = [
            int('fever' in request.form),
            int('cough' in request.form),
            int('headache' in request.form),
            int('fatigue' in request.form),
            int('nausea' in request.form)
        ]
        
        prediction = model.predict([symptoms])[0]
        recommendation = services[prediction]
        probs = model.predict_proba([symptoms])
        confidence = f"{max(probs[0]) * 100:.0f}%"

    return render_template('index.html', prediction=prediction, recommendation=recommendation, confidence=confidence)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)