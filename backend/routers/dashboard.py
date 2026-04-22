"""Dashboard API — aggregated stats and overview data."""

from fastapi import APIRouter
from models.schemas import DashboardStats

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats():
    """Get aggregated dashboard statistics.

    In production, this would query Firestore/BigQuery.
    For MVP, returns realistic demo data.
    """
    return DashboardStats(
        active_alerts=4,
        routes_monitored=23,
        suppliers_tracked=18,
        overall_risk_score=67.5,
        disruptions_prevented_this_month=7,
        cost_savings_estimate=1245000.0,  # ₹12.45 lakh
        top_risk_regions=[
            {"region": "Western Maharashtra", "risk": 85, "type": "weather"},
            {"region": "JNPT Port", "risk": 72, "type": "port_congestion"},
            {"region": "Gujarat Corridor", "risk": 65, "type": "supplier_failure"},
            {"region": "Delhi-NCR", "risk": 58, "type": "infrastructure"},
            {"region": "Chennai Port", "risk": 42, "type": "port_congestion"},
        ],
    )
