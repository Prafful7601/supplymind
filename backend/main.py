"""SupplyMind — AI-Powered Predictive Supply Chain Resilience Engine.

Main FastAPI application entry point.
"""

import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import (
    disruptions_router,
    routes_router,
    suppliers_router,
    playbooks_router,
    dashboard_router,
)

app = FastAPI(
    title="SupplyMind API",
    description=(
        "AI-powered predictive supply chain resilience engine. "
        "Detects disruptions before they cascade, auto-generates optimized rerouting, "
        "and provides real-time resilience scoring for logistics networks."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routers
app.include_router(disruptions_router)
app.include_router(routes_router)
app.include_router(suppliers_router)
app.include_router(playbooks_router)
app.include_router(dashboard_router)


@app.get("/", tags=["Health"])
async def root():
    return {
        "name": "SupplyMind API",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs",
        "endpoints": {
            "disruption_analysis": "/disruptions/analyze",
            "route_optimization": "/routes/optimize",
            "supplier_risk": "/suppliers/assess",
            "playbook_generation": "/playbooks/generate",
            "demand_forecast": "/forecast/demand",
            "dashboard": "/dashboard/stats",
        },
    }


@app.get("/health", tags=["Health"])
async def health():
    """Health check for Cloud Run."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True,
    )
