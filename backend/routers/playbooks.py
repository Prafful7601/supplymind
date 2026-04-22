"""Playbook & Demand Forecast APIs."""

from fastapi import APIRouter, HTTPException
from models.schemas import (
    PlaybookRequest,
    PlaybookResponse,
    DemandForecastRequest,
    DemandForecastResponse,
)
from services import generate_playbook, forecast_demand

router = APIRouter(tags=["Playbooks & Forecasting"])


# ── Contingency Playbooks ──────────────────────────────

@router.post("/playbooks/generate", response_model=PlaybookResponse)
async def create_playbook(request: PlaybookRequest):
    """Generate an AI-powered contingency playbook for a disruption scenario.

    Returns structured immediate, short-term, and long-term actions
    with responsible parties, timelines, and priorities.
    """
    try:
        result = await generate_playbook(
            disruption_type=request.disruption_type.value,
            severity=request.severity.value,
            affected_region=request.affected_region,
            affected_routes=request.affected_routes,
            supply_chain_description=request.supply_chain_description,
            available_alternatives=request.available_alternatives,
            time_constraint_hours=request.time_constraint_hours,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Playbook generation failed: {str(e)}")


@router.get("/playbooks/demo")
async def demo_playbook():
    """Generate a demo playbook for a flooding scenario."""
    try:
        result = await generate_playbook(
            disruption_type="weather",
            severity="high",
            affected_region="Mumbai-Pune Expressway, Western Maharashtra",
            affected_routes=["Mumbai → Pune via Expressway", "Mumbai → Nashik via Kasara Ghat"],
            supply_chain_description=(
                "FMCG distribution network with central warehouse in Mumbai (Bhiwandi). "
                "Daily dispatches to 15 distribution centers across Maharashtra, Gujarat, and MP. "
                "Primary routes: Mumbai-Pune Expressway (40% of volume), Mumbai-Nashik NH3 (25%), "
                "Mumbai-Ahmedabad NH48 (35%). Fleet: 120 trucks, avg load 15 tonnes. "
                "Perishable goods constitute 30% of cargo."
            ),
            available_alternatives=[
                "Mumbai-Pune via Old Highway (NH4 bypass)",
                "Re-route via Satara for southern destinations",
                "Rail freight via Konkan Railway (limited capacity)",
                "Temporary warehousing at Panvel",
            ],
            time_constraint_hours=72,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo playbook failed: {str(e)}")


# ── Demand Forecasting ─────────────────────────────────

@router.post("/forecast/demand", response_model=DemandForecastResponse)
async def create_forecast(request: DemandForecastRequest):
    """Forecast demand with external signal correlation.

    Uses Gemini to correlate historical patterns with upcoming events
    (festivals, weather, sports events, etc.) for smarter inventory planning.
    """
    try:
        result = await forecast_demand(
            product_category=request.product_category,
            region=request.region,
            historical_data=request.historical_data,
            time_horizon_days=request.time_horizon_days,
            external_events=request.external_events,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demand forecasting failed: {str(e)}")


@router.get("/forecast/demo")
async def demo_forecast():
    """Demo demand forecast for FMCG in North India."""
    try:
        result = await forecast_demand(
            product_category="FMCG — Beverages & Packaged Foods",
            region="North India (Delhi-NCR, UP, Rajasthan, Punjab)",
            historical_data=(
                "Monthly sales (units, last 6 months): "
                "Oct: 125000, Nov: 180000 (Diwali spike), Dec: 110000, "
                "Jan: 95000, Feb: 100000, Mar: 115000"
            ),
            time_horizon_days=42,
            external_events=[
                "IPL 2026 starts April 25 — expect 1.5x snack demand during match days",
                "Heatwave predicted: IMD forecasts 45°C+ in Rajasthan/UP for next 3 weeks",
                "Ramadan ending May 1 — Eid celebrations expected to spike sweets demand",
                "State elections in UP — political rallies may disrupt urban logistics",
                "Summer school vacations begin — family travel increases",
            ],
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo forecast failed: {str(e)}")
