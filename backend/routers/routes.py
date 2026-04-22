"""Smart Rerouting API — route optimization with disruption avoidance."""

from fastapi import APIRouter, HTTPException
from models.schemas import RouteRequest, RouteResponse
from services import get_optimized_routes

router = APIRouter(prefix="/routes", tags=["Smart Rerouting"])


@router.post("/optimize", response_model=RouteResponse)
async def optimize_route(request: RouteRequest):
    """Find optimal routes between origin and destination.

    Considers active disruptions, cargo type, and priority (fastest/cheapest/safest/balanced).
    Returns recommended route + alternatives with risk scores.
    """
    try:
        result = await get_optimized_routes(
            origin=request.origin,
            destination=request.destination,
            waypoints=request.waypoints or None,
            avoid_regions=request.avoid_regions or None,
            priority=request.priority,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Route optimization failed: {str(e)}")


@router.get("/demo")
async def demo_routes():
    """Demo route optimization: Mumbai to Delhi avoiding flood zones."""
    try:
        result = await get_optimized_routes(
            origin="Mumbai, Maharashtra, India",
            destination="Delhi, India",
            avoid_regions=["Pune-Lonavala (flooding)", "Gurugram (protests)"],
            priority="safest",
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demo routing failed: {str(e)}")
