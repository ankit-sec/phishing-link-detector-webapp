from flask import Flask, render_template, request, jsonify
import pickle

import os
print("Current working directory:", os.getcwd())
print("Templates path exists?", os.path.exists(os.path.join(os.getcwd(), "templates", "index.html")))


app = Flask(__name__)

# Load ML model
with open("phishing_model.pkl", "rb") as f:
    model = pickle.load(f)

# Feature extraction
def extract_features(url):
    features = []
    features.append(int(url.startswith("https")))
    features.append(int("@" in url))
    features.append(len(url))
    features.append(int("-" in url or any(c.isdigit() for c in url)))
    features.append(url.count('.'))
    return features

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# API endpoint to check URL
@app.route("/check_url", methods=["POST"])
def check_url():
    url = request.json['url']
    features = [extract_features(url)]
    prob = model.predict_proba(features)[0][1]

    # Rule-based adjustment
    if not url.startswith("https"): prob += 0.05
    if "@" in url: prob += 0.05
    prob = min(prob,1.0)

    # Risk categorization
    if prob < 0.3:
        risk = "Safe"
    elif prob < 0.7:
        risk = "Suspicious"
    else:
        risk = "Highly Suspicious"
    return jsonify({"risk": risk, "probability": round(prob*100,1)})

if __name__ == "__main__":
    app.run(debug=True)
