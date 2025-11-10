# API Server (Personalized)

Your name is already set to **Sophia Young** in `app.py`.

## Steps
1. Copy your `salary_predict_model.ml` into this same folder.
2. Create & activate venv, install, run:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   python app.py
   ```
3. Visit http://127.0.0.1:5002/ — the page will show **Sophia Young**.
4. POST to `/predict` with the same inputs you used in your notebook.