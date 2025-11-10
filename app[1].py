
from flask import Flask, request, jsonify, render_template_string
import joblib
import pandas as pd
from pathlib import Path

APP_NAME = "Salary Prediction API"
YOUR_NAME = "Sophia Young"

MODEL_PATH = Path(__file__).parent / "salary_predict_model.ml"
if not MODEL_PATH.exists():
    raise FileNotFoundError("Model file not found. Copy your salary_predict_model.ml here.")

model = joblib.load(MODEL_PATH)

app = Flask(__name__)

HOME_HTML = '''<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>{{ app_name }}</title>
    <style>
      body { font-family: Arial, Helvetica, sans-serif; margin: 2rem; }
      code { background: #f4f4f4; padding: 2px 4px; }
      .box { border:1px solid #ddd; padding:1rem; border-radius:8px; max-width:720px; }
    </style>
  </head>
  <body>
    <h1>{{ app_name }}</h1>
    <p>Built by <strong>{{ your_name }}</strong></p>
    <div class="box">
      <h3>POST /predict</h3>
      <p>Send JSON with keys:</p>
      <pre><code>{
  "age": 27,
  "gender": 0,
  "country": 55,
  "highest_deg": 3,
  "coding_exp": 4,
  "title": 13,
  "company_size": 2
}</code></pre>
      <p>Example (curl):</p>
      <pre><code>curl -X POST http://127.0.0.1:5002/predict \
  -H "Content-Type: application/json" \
  -d '{ "age":27, "gender":0, "country":55, "highest_deg":3, "coding_exp":4, "title":13, "company_size":2 }'</code></pre>
    </div>
  </body>
</html>'''

@app.route("/", methods=["GET"])
def home():
    return render_template_string(HOME_HTML, app_name=APP_NAME, your_name=YOUR_NAME)

@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(force=True)
    expected = ["age","gender","country","highest_deg","coding_exp","title","company_size"]
    miss = [c for c in expected if c not in payload]
    if miss:
        return jsonify({"error": f"Missing keys: {miss}", "received": payload}), 400
    X = pd.DataFrame([payload])[expected]
    try:
        pred = float(model.predict(X)[0])
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    return jsonify({"predicted_salary": round(pred, 2), "inputs": payload})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
