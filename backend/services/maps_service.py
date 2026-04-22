"""Google Maps Service — route optimization and geospatial intelligence.

Handles:
- Multi-route optimization with alternatives
- Risk-aware routing (avoiding disruption zones)
- Distance/duration/cost calculations
"""

import os
import uuid
import googlemaps
from datetime import datetime


gmaps = googlemaps.Client(key=os.getenv("GOOGLE_MAPS_API_KEY"))


async def get_optimized_routes(
    origin: str,
    destination: str,
    waypoints: list[str] | None = None,
    avoid_regions: list[str] | None = None,
    priority: str = "balanced",
) -> dict:
    """Get multiple route options between origin and destination.

    Args:
        origin: Starting point (address or "lat,lng")
        destination: End point
        waypoints: Intermediate stops
        avoid_regions: Regions to avoid (disruption zones)
        priority: 'fastest', 'cheapest', 'safest', 'balanced'

    Returns:
        Dict with recommended_route, alternatives, and analysis
    """
    try:
        # Get directions with alternatives
        directions = gmaps.directions(
            origin=origin,
            destination=destination,
            waypoints=waypoints,
            alternatives=True,
            mode="driving",
            departure_time=datetime.now(),
            traffic_model="best_guess",
        )

        routes = []
        for i, route in enumerate(directions):
            leg = route["legs"][0]
            distance_km = leg["distance"]["value"] / 1000
            duration_hours = leg["duration"]["value"] / 3600

            # Calculate estimated cost (rough: ₹15/km for trucking in India)
            cost_per_km = 15.0
            estimated_cost = distance_km * cost_per_km

            # Calculate risk score based on disruption avoidance
            risk_score = _calculate_route_risk(route, avoid_regions or [])

            # Extract polyline for map rendering
            polyline = route.get("overview_polyline", {}).get("points", "")

            route_option = {
                "id": f"ROUTE-{uuid.uuid4().hex[:8].upper()}",
                "name": f"Route {chr(65 + i)}",  # Route A, B, C...
                "distance_km": round(distance_km, 1),
                "duration_hours": round(duration_hours, 2),
                "estimated_cost": round(estimated_cost, 2),
                "risk_score": risk_score,
                "route_summary": route["summary"],
                "waypoints": [
                    {
                        "lat": step["end_location"]["lat"],
                        "lng": step["end_location"]["lng"],
                        "instruction": step.get("html_instructions", ""),
                    }
                    for step in leg["steps"][::max(1, len(leg["steps"]) // 5)]  # Sample 5 waypoints
                ],
                "avoids_disruptions": [],
                "polyline": polyline,
            }

            # Check if route avoids disruption regions
            if avoid_regions:
                route_summary_lower = route["summary"].lower()
                for region in avoid_regions:
                    if region.lower() not in route_summary_lower:
                        route_option["avoids_disruptions"].append(region)

            routes.append(route_option)

        # Sort by priority
        if priority == "fastest":
            routes.sort(key=lambda r: r["duration_hours"])
        elif priority == "cheapest":
            routes.sort(key=lambda r: r["estimated_cost"])
        elif priority == "safest":
            routes.sort(key=lambda r: r["risk_score"])
        else:  # balanced
            routes.sort(
                key=lambda r: (
                    r["risk_score"] * 0.4
                    + (r["duration_hours"] / max(r["duration_hours"] for r in routes) * 100) * 0.3
                    + (r["estimated_cost"] / max(r["estimated_cost"] for r in routes) * 100) * 0.3
                )
            )

        recommended = routes[0] if routes else None
        alternatives = routes[1:] if len(routes) > 1 else []

        return {
            "recommended_route": recommended,
            "alternatives": alternatives,
            "disruptions_avoided": list(set(
                d for r in routes for d in r["avoids_disruptions"]
            )),
            "analysis": _generate_route_analysis(recommended, alternatives, priority),
        }

    except googlemaps.exceptions.ApiError as e:
        # Fallback with mock data if API fails (for demo/development)
        return _mock_routes(origin, destination, avoid_regions)


def _calculate_route_risk(route: dict, avoid_regions: list[str]) -> float:
    """Calculate risk score for a route (0-100, lower = safer)."""
    base_risk = 25.0  # Base risk for any route

    # Increase risk if route passes through disruption zones
    summary = route.get("summary", "").lower()
    for region in avoid_regions:
        if region.lower() in summary:
            base_risk += 20.0

    # Longer routes have slightly higher risk
    distance = route["legs"][0]["distance"]["value"] / 1000
    if distance > 500:
        base_risk += 10
    if distance > 1000:
        base_risk += 10

    return min(round(base_risk, 1), 100.0)


def _generate_route_analysis(recommended: dict, alternatives: list, priority: str) -> str:
    """Generate a human-readable analysis of the routing options."""
    if not recommended:
        return "No routes found."

    analysis = f"Recommended: {recommended['name']} ({recommended['route_summary']}) — "
    analysis += f"{recommended['distance_km']}km, ~{recommended['duration_hours']:.1f}hrs, "
    analysis += f"₹{recommended['estimated_cost']:,.0f}, risk score: {recommended['risk_score']}/100. "

    if alternatives:
        analysis += f"{len(alternatives)} alternative(s) available. "

    if priority == "safest":
        analysis += "Optimized for lowest risk."
    elif priority == "fastest":
        analysis += "Optimized for shortest travel time."
    elif priority == "cheapest":
        analysis += "Optimized for lowest cost."
    else:
        analysis += "Balanced across risk, time, and cost."

    return analysis


def _mock_routes(origin: str, destination: str, avoid_regions: list[str] | None = None) -> dict:
    """Fallback mock routes for development/demo."""
    routes = [
        {
            "id": "ROUTE-MOCK01",
            "name": "Route A (Primary Highway)",
            "distance_km": 1384.0,
            "duration_hours": 22.5,
            "estimated_cost": 20760.0,
            "risk_score": 35.0,
            "route_summary": f"{origin} → NH48 → {destination}",
            "waypoints": [],
            "avoids_disruptions": avoid_regions or [],
            "polyline": None,
        },
        {
            "id": "ROUTE-MOCK02",
            "name": "Route B (Coastal Route)",
            "distance_km": 1520.0,
            "duration_hours": 25.0,
            "estimated_cost": 22800.0,
            "risk_score": 20.0,
            "route_summary": f"{origin} → Coastal Hwy → {destination}",
            "waypoints": [],
            "avoids_disruptions": avoid_regions or [],
            "polyline": None,
        },
        {
            "id": "ROUTE-MOCK03",
            "name": "Route C (Interior Route)",
            "distance_km": 1450.0,
            "duration_hours": 26.5,
            "estimated_cost": 21750.0,
            "risk_score": 15.0,
            "route_summary": f"{origin} → Interior → {destination}",
            "waypoints": [],
            "avoids_disruptions": avoid_regions or [],
            "polyline": None,
        },
    ]

    return {
        "recommended_route": routes[0],
        "alternatives": routes[1:],
        "disruptions_avoided": avoid_regions or [],
        "analysis": f"Mock routes generated from {origin} to {destination}. Connect Google Maps API for real data.",
    }


async def geocode_address(address: str) -> dict | None:
    """Geocode an address to lat/lng coordinates."""
    try:
        results = gmaps.geocode(address)
        if results:
            location = results[0]["geometry"]["location"]
            return {
                "lat": location["lat"],
                "lng": location["lng"],
                "formatted_address": results[0]["formatted_address"],
            }
    except Exception:
        pass
    return None
