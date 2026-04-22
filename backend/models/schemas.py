"""SupplyMind data models."""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


# ── Enums ──────────────────────────────────────────────

class DisruptionType(str, Enum):
    WEATHER = "weather"
    GEOPOLITICAL = "geopolitical"
    SUPPLIER_FAILURE = "supplier_failure"
    PORT_CONGESTION = "port_congestion"
    INFRASTRUCTURE = "infrastructure"
    DEMAND_SPIKE = "demand_spike"
    LABOR = "labor"

class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class SupplierRiskLevel(str, Enum):
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    CRITICAL = "critical"


# ── Disruption Radar ───────────────────────────────────

class SignalInput(BaseModel):
    """Raw signal data for disruption analysis."""
    region: str = Field(..., description="Geographic region (e.g., 'Mumbai-Delhi corridor')")
    signal_type: str = Field(..., description="Type of signal: weather, news, traffic, port, social_media")
    description: str = Field(..., description="Raw signal description or data")
    source: str = Field(default="manual", description="Source of the signal")
    timestamp: Optional[datetime] = None

class DisruptionAnalysisRequest(BaseModel):
    """Request to analyze multiple signals for disruptions."""
    signals: list[SignalInput] = Field(..., min_length=1)
    supply_chain_context: Optional[str] = Field(
        default=None,
        description="Context about the supply chain (routes, suppliers, cargo type)"
    )

class DisruptionAlert(BaseModel):
    """A detected or predicted disruption."""
    id: str
    disruption_type: DisruptionType
    severity: Severity
    probability: float = Field(..., ge=0, le=1, description="Probability 0-1")
    title: str
    description: str
    affected_region: str
    affected_routes: list[str] = []
    estimated_impact_hours: Optional[int] = None
    recommended_actions: list[str] = []
    source_signals: list[str] = []
    detected_at: datetime

class DisruptionAnalysisResponse(BaseModel):
    """Response from disruption analysis."""
    alerts: list[DisruptionAlert]
    overall_risk_score: float = Field(..., ge=0, le=100)
    analysis_summary: str


# ── Smart Rerouting ────────────────────────────────────

class RouteRequest(BaseModel):
    """Request for route optimization."""
    origin: str = Field(..., description="Origin address or lat,lng")
    destination: str = Field(..., description="Destination address or lat,lng")
    waypoints: list[str] = Field(default=[], description="Intermediate stops")
    avoid_regions: list[str] = Field(default=[], description="Regions to avoid due to disruptions")
    cargo_type: Optional[str] = None
    priority: str = Field(default="balanced", description="'fastest', 'cheapest', 'safest', 'balanced'")

class RouteOption(BaseModel):
    """A single route alternative."""
    id: str
    name: str
    distance_km: float
    duration_hours: float
    estimated_cost: float
    risk_score: float = Field(..., ge=0, le=100)
    route_summary: str
    waypoints: list[dict] = []
    avoids_disruptions: list[str] = []
    polyline: Optional[str] = None

class RouteResponse(BaseModel):
    """Response with multiple route options."""
    recommended_route: RouteOption
    alternatives: list[RouteOption]
    disruptions_avoided: list[str]
    analysis: str


# ── Supplier Risk ──────────────────────────────────────

class Supplier(BaseModel):
    """Supplier information."""
    id: str
    name: str
    location: str
    category: str = Field(..., description="e.g., 'raw_materials', 'packaging', 'logistics'")
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    on_time_delivery_rate: float = Field(default=0.85, ge=0, le=1)
    defect_rate: float = Field(default=0.02, ge=0, le=1)
    financial_health_score: float = Field(default=70, ge=0, le=100)
    years_of_relationship: int = Field(default=1)
    alternative_suppliers_count: int = Field(default=0)

class SupplierRiskScore(BaseModel):
    """Risk assessment for a supplier."""
    supplier_id: str
    supplier_name: str
    overall_risk: SupplierRiskLevel
    risk_score: float = Field(..., ge=0, le=100)
    geographic_risk: float = Field(..., ge=0, le=100)
    reliability_risk: float = Field(..., ge=0, le=100)
    financial_risk: float = Field(..., ge=0, le=100)
    concentration_risk: float = Field(..., ge=0, le=100)
    risk_factors: list[str]
    recommendations: list[str]

class SupplierRiskRequest(BaseModel):
    """Request to assess supplier risks."""
    suppliers: list[Supplier]
    active_disruptions: list[str] = Field(default=[], description="Currently active disruption regions")

class SupplierRiskResponse(BaseModel):
    """Response with supplier risk assessments."""
    assessments: list[SupplierRiskScore]
    high_risk_count: int
    network_resilience_score: float
    summary: str


# ── Demand Forecasting ─────────────────────────────────

class DemandForecastRequest(BaseModel):
    """Request for demand forecasting."""
    product_category: str
    region: str
    historical_data: Optional[str] = Field(default=None, description="CSV or description of historical sales")
    time_horizon_days: int = Field(default=30, ge=7, le=90)
    external_events: list[str] = Field(default=[], description="Upcoming events (festivals, weather, etc.)")

class DemandForecast(BaseModel):
    """Demand forecast result."""
    period: str
    predicted_demand: float
    confidence: float
    influencing_factors: list[str]

class DemandForecastResponse(BaseModel):
    """Response with demand predictions."""
    forecasts: list[DemandForecast]
    recommendations: list[str]
    external_factors_impact: str
    summary: str


# ── Contingency Playbook ──────────────────────────────

class PlaybookRequest(BaseModel):
    """Request to generate a contingency playbook."""
    disruption_type: DisruptionType
    severity: Severity
    affected_region: str
    affected_routes: list[str] = []
    supply_chain_description: str = Field(
        ..., description="Description of the supply chain topology"
    )
    available_alternatives: list[str] = Field(default=[], description="Known alternative routes/suppliers")
    time_constraint_hours: Optional[int] = None

class PlaybookStep(BaseModel):
    """A single step in the contingency playbook."""
    step_number: int
    action: str
    responsible_party: str
    timeline: str
    priority: Severity
    details: str

class PlaybookResponse(BaseModel):
    """Generated contingency playbook."""
    title: str
    disruption_summary: str
    immediate_actions: list[PlaybookStep]
    short_term_actions: list[PlaybookStep]
    long_term_actions: list[PlaybookStep]
    estimated_recovery_time: str
    cost_impact_estimate: str
    communication_plan: str


# ── Dashboard ──────────────────────────────────────────

class DashboardStats(BaseModel):
    """Overall dashboard statistics."""
    active_alerts: int
    routes_monitored: int
    suppliers_tracked: int
    overall_risk_score: float
    disruptions_prevented_this_month: int
    cost_savings_estimate: float
    top_risk_regions: list[dict]
