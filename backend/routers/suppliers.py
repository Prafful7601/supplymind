"""Supplier Risk API — assess and monitor supplier network health."""

from fastapi import APIRouter, HTTPException
from models.schemas import SupplierRiskRequest, SupplierRiskResponse, Supplier
from services import analyze_supplier_risks

router = APIRouter(prefix="/suppliers", tags=["Supplier Risk"])


@router.post("/assess", response_model=SupplierRiskResponse)
async def assess_supplier_risk(request: SupplierRiskRequest):
    """Assess risk scores for all suppliers in the network.

    Combines quantitative metrics with Gemini's qualitative analysis
    to generate comprehensive risk profiles.
    """
    try:
        suppliers_data = [s.model_dump() for s in request.suppliers]
        result = await analyze_supplier_risks(suppliers_data, request.active_disruptions)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Supplier risk assessment failed: {str(e)}")


@router.get("/demo")
async def demo_supplier_risk():
    """Demo supplier risk assessment with sample supplier network."""
    demo_suppliers = [
        {
            "id": "SUP-001",
            "name": "Tata Chemicals Ltd",
            "location": "Mumbai, Maharashtra",
            "category": "raw_materials",
            "on_time_delivery_rate": 0.94,
            "defect_rate": 0.01,
            "financial_health_score": 88,
            "years_of_relationship": 8,
            "alternative_suppliers_count": 3,
        },
        {
            "id": "SUP-002",
            "name": "Gujarat Packaging Co",
            "location": "Vadodara, Gujarat",
            "category": "packaging",
            "on_time_delivery_rate": 0.82,
            "defect_rate": 0.04,
            "financial_health_score": 62,
            "years_of_relationship": 2,
            "alternative_suppliers_count": 1,
        },
        {
            "id": "SUP-003",
            "name": "Rajasthan Minerals",
            "location": "Jaipur, Rajasthan",
            "category": "raw_materials",
            "on_time_delivery_rate": 0.78,
            "defect_rate": 0.06,
            "financial_health_score": 55,
            "years_of_relationship": 1,
            "alternative_suppliers_count": 0,
        },
        {
            "id": "SUP-004",
            "name": "Southern Logistics Partners",
            "location": "Chennai, Tamil Nadu",
            "category": "logistics",
            "on_time_delivery_rate": 0.91,
            "defect_rate": 0.02,
            "financial_health_score": 75,
            "years_of_relationship": 5,
            "alternative_suppliers_count": 4,
        },
        {
            "id": "SUP-005",
            "name": "Bengal Raw Materials Hub",
            "location": "Kolkata, West Bengal",
            "category": "raw_materials",
            "on_time_delivery_rate": 0.86,
            "defect_rate": 0.03,
            "financial_health_score": 70,
            "years_of_relationship": 3,
            "alternative_suppliers_count": 2,
        },
    ]

    active_disruptions = [
        "Heavy flooding in Western Maharashtra — Mumbai-Pune corridor",
        "Port congestion at JNPT Navi Mumbai — 4+ day delays",
        "Chemical plant shutdown in Vadodara, Gujarat",
    ]

    try:
        result = await analyze_supplier_risks(demo_suppliers, active_disruptions)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo assessment failed: {str(e)}")
