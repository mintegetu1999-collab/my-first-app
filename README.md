# MARKET AI backend

## Render settings
- Root Directory: `backend`
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

Add `TWELVE_DATA_API_KEY` in Render's Environment settings.

After deployment, open `https://YOUR-SERVICE.onrender.com/health`.
A working service returns `{"ok":true}`.

This backend supplies market data for educational chart analysis. It does not place trades or guarantee predictions.
