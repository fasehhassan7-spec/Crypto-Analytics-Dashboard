# 🚀 CryptoSphere — Render Deployment Guide

## Why Render?
- ✅ Free tier (no credit card needed)
- ✅ Supports two services: web dashboard + ETL background worker
- ✅ Sleeps after 15 min inactivity → wakes in ~30 sec on first visit
- ✅ Auto-deploys on every GitHub push

---

## Step 1 — Push to GitHub

1. Create a new repo on GitHub (e.g. `cryptosphere`)
2. Add these files to the repo root:
   ```
   analysis.py
   dashboard.py
   database.py
   etl_pipeline.py
   extract.py
   load.py
   transform.py
   requirements.txt
   render.yaml
   Procfile
   .gitignore
   ```
3. **DO NOT push your `.env` file** — it has secrets

---

## Step 2 — Deploy on Render

### Option A — Using render.yaml (Recommended, one-click)

1. Go to [https://render.com](https://render.com) → Sign up / Log in
2. Click **"New +"** → **"Blueprint"**
3. Connect your GitHub repo
4. Render will detect `render.yaml` and create **two services** automatically:
   - `cryptosphere-dashboard` (Web Service — your Streamlit app)
   - `cryptosphere-etl` (Background Worker — runs ETL every 5 min)

### Option B — Manual (if Blueprint doesn't work)

**Dashboard (Web Service):**
1. New → Web Service → Connect repo
2. Build command: `pip install -r requirements.txt`
3. Start command: `streamlit run dashboard.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`

**ETL Worker (Background Worker):**
1. New → Background Worker → Connect same repo
2. Build command: `pip install -r requirements.txt`
3. Start command: `python etl_pipeline.py`

---

## Step 3 — Set Environment Variables

For **both** services, add these environment variables in Render dashboard:

| Key | Value |
|-----|-------|
| `SUPABASE_URL` | your supabase url |
| `SUPABASE_KEY` | your supabase anon key |
| `GEMINI_API_KEY` | your gemini key (dashboard only) |

---

## Step 4 — Done! 🎉

- Your dashboard will be live at: `https://cryptosphere-dashboard.onrender.com`
- ETL worker runs in the background every 5 minutes, keeping Supabase data fresh
- When someone visits the URL after sleep, it wakes up in ~30 seconds

---

## Local Development

```bash
# Create .env file with your keys (already done)
pip install -r requirements.txt

# Run ETL once
python etl_pipeline.py

# Run dashboard
streamlit run dashboard.py
```

---

## Notes
- The free Render tier gives 750 hours/month per service
- With 2 services (dashboard + worker), you have ~375 hrs each — enough for always-on with sleep
- The ETL worker does NOT sleep (background workers stay alive on free tier!)
- Only the web dashboard sleeps after inactivity
