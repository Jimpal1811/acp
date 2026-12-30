# BSCS11804 Large Cloud Demo (With UI)

## Folder Structure
- `app.py` — Flask app serving styled dashboard (`/`) and REST endpoints (`/api/student`, `/api/comparison`, `/api/health`)
- `templates/index.html` — Warm golden/light-orange UI + interactive API tester + comparison table
- `data/comparison.json` — Student records & S3 vs DynamoDB comparison dataset
- `requirements.txt` — Python dependencies (`flask`, `gunicorn`)
- `render.yaml` — Render Free Tier blueprint configuration

## Run Locally
```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000/`

## Deploy on Render
1. Push folder contents to GitHub (`main` branch).
2. On Render: **New +** -> **Web Service** -> select repo.
3. Build: `pip install -r requirements.txt`
4. Start: `gunicorn app:app`
5. Env var: `FLASK_DEBUG=0`
