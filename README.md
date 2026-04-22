# SupplyMind — AI-Powered Predictive Supply Chain Resilience Engine

> Google Solution Challenge 2026 | Smart Supply Chains Track
> Built with Google Gemini, Maps Platform, Cloud Run, Firebase & BigQuery

## Quick Start

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Copy env template and add your keys
cp .env.example .env
# Edit .env with your GEMINI_API_KEY and GOOGLE_MAPS_API_KEY

# Run the server
python main.py
```

API docs available at: http://localhost:8000/docs

### 2. Frontend Setup

```bash
npm create vite@latest frontend -- --template react
cd frontend
npm install recharts lucide-react
# Copy the SupplyMind_Dashboard.jsx content into src/App.jsx
npm run dev
```

Frontend runs at: http://localhost:5173

### 3. Get API Keys

- **Gemini API**: https://aistudio.google.com/apikey
- **Google Maps**: https://console.cloud.google.com/apis (enable Directions API, Geocoding API)

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/disruptions/analyze` | POST | Analyze signals for disruptions |
| `/disruptions/demo` | GET | Run demo with 5 sample signals |
| `/routes/optimize` | POST | Get optimized routes |
| `/routes/demo` | GET | Demo Mumbai→Delhi routing |
| `/suppliers/assess` | POST | Assess supplier risk network |
| `/suppliers/demo` | GET | Demo with 5 Indian suppliers |
| `/playbooks/generate` | POST | Generate contingency playbook |
| `/playbooks/demo` | GET | Demo flooding playbook |
| `/forecast/demand` | POST | Forecast demand with signals |
| `/forecast/demo` | GET | Demo FMCG forecast |
| `/dashboard/stats` | GET | Dashboard overview stats |

## Deploy to Cloud Run

```bash
# Build and push
gcloud builds submit --tag gcr.io/YOUR_PROJECT/supplymind
# Deploy
gcloud run deploy supplymind \
  --image gcr.io/YOUR_PROJECT/supplymind \
  --platform managed \
  --region asia-south1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=xxx,GOOGLE_MAPS_API_KEY=xxx
```

## Team Task Split

| Member | Responsibility |
|--------|---------------|
| **Person 1 (Lead/Backend)** | FastAPI backend, Gemini service, Cloud Run deployment |
| **Person 2 (Frontend)** | React dashboard, charts, responsive design |
| **Person 3 (Data/ML)** | BigQuery pipelines, demand forecasting model, data collection |
| **Person 4 (Integration)** | Google Maps integration, Firebase auth, demo video |

## Tech Stack

- **AI**: Gemini 2.0 Flash API, Vertex AI
- **Cloud**: Cloud Run, Cloud Pub/Sub, BigQuery, Cloud Storage
- **Maps**: Maps JavaScript API, Routes API, Places API
- **Frontend**: React, Recharts, Tailwind CSS
- **Backend**: Python, FastAPI, Pydantic
- **Auth/DB**: Firebase Auth, Firestore
