"""Disruption Radar API — analyze signals and detect supply chain threats."""

from fastapi import APIRouter, HTTPException
from models.schemas import (
    DisruptionAnalysisRequest,
    DisruptionAnalysisResponse,
    SignalInput,
)
from services import analyze_disruptions

router = APIRouter(prefix="/disruptions", tags=["Disruption Radar"])


@router.post("/analyze", response_model=DisruptionAnalysisResponse)
async def analyze_signals(request: DisruptionAnalysisRequest):
    """Analyze multiple signals to detect/predict supply chain disruptions.

    Sends signals to Gemini for cross-modal correlation analysis.
    Returns disruption alerts with severity, probability, and recommended actions.
    """
    try:
        signals_data = [s.model_dump() for s in request.signals]
        result = await analyze_disruptions(signals_data, request.supply_chain_context)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/demo")
async def demo_analysis():
    """Run a demo disruption analysis with sample signals.

    Great for testing the system without providing real data.
    """
    demo_signals = [
        {
            "region": "Mumbai-Pune Expressway",
            "signal_type": "weather",
            "description": "IMD issues red alert: Heavy rainfall expected (200mm+) in Western Maharashtra for next 72 hours. Landslide warnings for Lonavala-Khandala stretch.",
            "source": "IMD Weather API",
        },
        {
            "region": "JNPT Port, Navi Mumbai",
            "signal_type": "port",
            "description": "Container dwell time increased 40% over last week. 12 vessels queued for berth. Average wait time: 4.2 days (up from 2.1 days).",
            "source": "Port Authority Data",
        },
        {
            "region": "Gujarat Industrial Corridor",
            "signal_type": "news",
            "description": "Major chemical supplier Chemplast announces temporary shutdown of Vadodara plant for maintenance. Expected duration: 2 weeks. Supplies 30% of raw materials for pharma sector.",
            "source": "Reuters News Feed",
        },
        {
            "region": "Delhi-NCR",
            "signal_type": "traffic",
            "description": "NH-48 blocked near Gurugram due to farmer protests. Diversion adding 3-4 hours to Delhi-Jaipur route. No resolution expected for 48 hours.",
            "source": "Google Maps Traffic",
        },
        {
            "region": "Pan-India",
            "signal_type": "demand_spike",
            "description": "Flipkart Big Billion Days sale starting in 5 days. Last year saw 3.2x demand surge for electronics and FMCG. Warehouse capacity at 78%.",
            "source": "Internal Analytics",
        },
    ]

    try:
        result = await analyze_disruptions(
            demo_signals,
            context="National FMCG supply chain with primary routes: Mumbai-Delhi (NH48), Mumbai-Kolkata (NH6), Chennai-Bangalore (NH44). Key warehouses in Mumbai, Delhi, Hyderabad, Kolkata."
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo analysis failed: {str(e)}")
