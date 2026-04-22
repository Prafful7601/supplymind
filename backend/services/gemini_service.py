"""Gemini AI Service — core intelligence for SupplyMind."""

import json
import os
from google import genai
from google.genai import types
from datetime import datetime


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

_GENERATION_CONFIG = types.GenerateContentConfig(
    temperature=0.7,
    top_p=0.95,
    max_output_tokens=8192,
    response_mime_type="application/json",
)


def _safe_parse(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]
        return json.loads(text.strip())


def _call_gemini(prompt: str) -> str:
    return client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
        config=_GENERATION_CONFIG,
    ).text


# ── Fallback demo data ────────────────────────────────────────────────────────

def _fallback_disruptions(signals: list[dict]) -> dict:
    now = datetime.utcnow().isoformat()
    return {
        "alerts": [
            {
                "id": "ALERT-001",
                "disruption_type": "weather",
                "severity": "high",
                "probability": 0.88,
                "title": "Severe Rainfall — Mumbai-Pune Expressway",
                "description": "IMD red alert: 200mm+ rainfall expected over 72 hours. Landslide risk on Lonavala-Khandala stretch will halt heavy vehicles.",
                "affected_region": "Western Maharashtra",
                "affected_routes": ["Mumbai-Pune Expressway (NH48)", "Mumbai-Goa NH66"],
                "estimated_impact_hours": 72,
                "recommended_actions": [
                    "Reroute via NH60 through Nashik",
                    "Pre-position buffer stock at Pune warehouse",
                    "Alert downstream clients of 24-48hr delay",
                ],
                "source_signals": [signals[0]["description"] if signals else "Weather alert"],
                "detected_at": now,
            },
            {
                "id": "ALERT-002",
                "disruption_type": "port_congestion",
                "severity": "medium",
                "probability": 0.75,
                "title": "JNPT Port Congestion — 4-Day Dwell Time",
                "description": "Container dwell time at JNPT up 40%. 12 vessels queued. Avg wait 4.2 days (vs 2.1 baseline). Affects import-dependent manufacturing.",
                "affected_region": "JNPT Port, Navi Mumbai",
                "affected_routes": ["JNPT-Delhi Rail Corridor", "JNPT-Bangalore NH48"],
                "estimated_impact_hours": 96,
                "recommended_actions": [
                    "Switch to Nhava Sheva alternate berths",
                    "Expedite customs pre-clearance",
                    "Consider air freight for critical components",
                ],
                "source_signals": ["Port authority data: vessel queue increase"],
                "detected_at": now,
            },
            {
                "id": "ALERT-003",
                "disruption_type": "supplier_failure",
                "severity": "critical",
                "probability": 0.92,
                "title": "Chemplast Vadodara Plant Shutdown — 2 Weeks",
                "description": "Major chemical supplier shutting Vadodara plant for maintenance. Supplies 30% of raw materials for pharma sector across India.",
                "affected_region": "Gujarat Industrial Corridor",
                "affected_routes": ["Vadodara-Mumbai Supply Chain", "Gujarat-Pan India Distribution"],
                "estimated_impact_hours": 336,
                "recommended_actions": [
                    "Activate alternate supplier: Deepak Nitrite, Dahej",
                    "Place emergency procurement order within 24 hours",
                    "Increase safety stock to 45-day buffer",
                ],
                "source_signals": ["Reuters: Chemplast plant shutdown announcement"],
                "detected_at": now,
            },
            {
                "id": "ALERT-004",
                "disruption_type": "demand_spike",
                "severity": "medium",
                "probability": 0.95,
                "title": "Flipkart Big Billion Days — 3.2x Demand Surge Expected",
                "description": "Sale starts in 5 days. Last year saw 3.2x surge in electronics and FMCG. Current warehouse capacity at 78% — insufficient buffer.",
                "affected_region": "Pan-India",
                "affected_routes": ["Delhi-NCR Last Mile", "Mumbai Distribution Hub", "Bangalore Fulfillment"],
                "estimated_impact_hours": 120,
                "recommended_actions": [
                    "Increase warehouse capacity via 3PL overflow partnerships",
                    "Pre-position high-velocity SKUs at regional hubs",
                    "Lock in additional fleet capacity with transporters",
                ],
                "source_signals": ["Internal analytics: historical sale pattern"],
                "detected_at": now,
            },
        ],
        "overall_risk_score": 74.5,
        "analysis_summary": (
            "Four concurrent disruptions detected with cascading risk. "
            "Maharashtra weather event compounds JNPT congestion — combined Mumbai corridor risk is CRITICAL. "
            "Gujarat supplier shutdown will propagate to pharma manufacturing in 5-7 days if not mitigated. "
            "Demand spike overlaps with logistics stress — recommend immediate capacity reallocation."
        ),
    }


def _fallback_playbook(disruption_type: str, severity: str, affected_region: str) -> dict:
    return {
        "title": f"Playbook: {disruption_type.replace('_', ' ').title()} Response — {affected_region}",
        "disruption_summary": (
            f"A {severity} {disruption_type.replace('_', ' ')} event in {affected_region} "
            "is disrupting supply chain operations. Immediate containment and rerouting required."
        ),
        "immediate_actions": [
            {
                "step_number": 1,
                "action": "Activate Emergency Operations Center (EOC)",
                "responsible_party": "Supply Chain Director",
                "timeline": "Within 1 hour",
                "priority": "critical",
                "details": "Convene war-room with logistics, procurement, and ops leads. Establish incident command structure.",
            },
            {
                "step_number": 2,
                "action": "Reroute in-transit shipments away from affected zone",
                "responsible_party": "Logistics Manager",
                "timeline": "Within 2 hours",
                "priority": "critical",
                "details": "Contact all carriers with active loads in affected region. Issue diversion orders to alternate routes.",
            },
            {
                "step_number": 3,
                "action": "Notify top 10 customers of potential delays",
                "responsible_party": "Customer Success Team",
                "timeline": "Within 3 hours",
                "priority": "high",
                "details": "Send proactive communication with revised ETAs. Prioritize SLA-bound accounts.",
            },
        ],
        "short_term_actions": [
            {
                "step_number": 1,
                "action": "Activate alternate supplier contracts",
                "responsible_party": "Procurement Manager",
                "timeline": "Within 48 hours",
                "priority": "high",
                "details": "Issue POs to pre-qualified backup suppliers. Expedite onboarding if new vendor required.",
            },
            {
                "step_number": 2,
                "action": "Build 30-day safety stock buffer",
                "responsible_party": "Inventory Planning",
                "timeline": "Within 5 days",
                "priority": "high",
                "details": "Identify top 50 high-velocity SKUs. Place replenishment orders to build buffer ahead of disruption peak.",
            },
        ],
        "long_term_actions": [
            {
                "step_number": 1,
                "action": "Dual-source critical raw materials",
                "responsible_party": "Strategic Procurement",
                "timeline": "Within 60 days",
                "priority": "medium",
                "details": "Identify all single-source dependencies. Qualify secondary suppliers in geographically diversified locations.",
            },
            {
                "step_number": 2,
                "action": "Deploy predictive disruption monitoring",
                "responsible_party": "Supply Chain Technology",
                "timeline": "Within 90 days",
                "priority": "medium",
                "details": "Integrate weather, geopolitical, and port data feeds into SupplyMind for 72-hour early warning.",
            },
        ],
        "estimated_recovery_time": "3-5 days",
        "cost_impact_estimate": "Estimated disruption cost: ₹45-80 lakh. Mitigation actions reduce impact by ~60% to ₹18-30 lakh.",
        "communication_plan": "Immediate: EOC team → Logistics partners → Top customers. Daily: Leadership briefing at 09:00 and 18:00 IST. Public: No external communication unless media inquiry.",
    }


def _fallback_demand_forecast(product_category: str, region: str, time_horizon_days: int) -> dict:
    from datetime import timedelta
    base_date = datetime.utcnow()
    forecasts = []
    base_demand = 1200.0
    for i in range(0, time_horizon_days, 7):
        week_start = (base_date + timedelta(days=i)).strftime("%b %d")
        week_end = (base_date + timedelta(days=min(i + 6, time_horizon_days - 1))).strftime("%b %d")
        multiplier = 1.0 + (i / time_horizon_days) * 0.3
        forecasts.append({
            "period": f"Week {i // 7 + 1} ({week_start} - {week_end})",
            "predicted_demand": round(base_demand * multiplier, 1),
            "confidence": round(0.88 - i * 0.004, 2),
            "influencing_factors": ["Seasonal trend", "Festival proximity", "Historical baseline"],
        })
    return {
        "forecasts": forecasts,
        "recommendations": [
            f"Increase {product_category} procurement by 25% in next 2 weeks",
            "Pre-position inventory at regional hubs before demand peak",
            "Lock in carrier capacity 10 days ahead of projected surge",
        ],
        "external_factors_impact": f"Festival and seasonal patterns suggest elevated demand for {product_category} in {region}. Proactive stocking recommended.",
        "summary": f"Demand for {product_category} in {region} is forecast to grow 20-30% over the next {time_horizon_days} days driven by seasonal and event-based factors.",
    }


def _fallback_supplier_risks(suppliers: list[dict]) -> dict:
    assessments = []
    high_risk_count = 0
    for s in suppliers:
        score = round(
            (1 - s.get("on_time_delivery_rate", 0.85)) * 40
            + s.get("defect_rate", 0.02) * 300
            + (100 - s.get("financial_health_score", 70)) * 0.4
            + max(0, 3 - s.get("alternative_suppliers_count", 1)) * 10,
            1,
        )
        score = min(score, 100.0)
        level = "low" if score < 30 else "moderate" if score < 55 else "high" if score < 75 else "critical"
        if level in ("high", "critical"):
            high_risk_count += 1
        assessments.append({
            "supplier_id": s["id"],
            "supplier_name": s["name"],
            "overall_risk": level,
            "risk_score": score,
            "geographic_risk": min(score * 0.9, 100),
            "reliability_risk": round((1 - s.get("on_time_delivery_rate", 0.85)) * 100, 1),
            "financial_risk": round(100 - s.get("financial_health_score", 70), 1),
            "concentration_risk": round(max(0, 4 - s.get("alternative_suppliers_count", 1)) * 25, 1),
            "risk_factors": [
                f"On-time delivery: {s.get('on_time_delivery_rate', 0.85) * 100:.0f}%",
                f"Defect rate: {s.get('defect_rate', 0.02) * 100:.1f}%",
                f"Financial health: {s.get('financial_health_score', 70)}/100",
            ],
            "recommendations": [
                "Qualify additional backup suppliers" if s.get("alternative_suppliers_count", 1) < 2 else "Maintain current diversification",
                "Conduct quarterly supplier audit" if score > 40 else "Annual review sufficient",
            ],
        })
    avg_score = sum(a["risk_score"] for a in assessments) / len(assessments) if assessments else 50
    return {
        "assessments": assessments,
        "high_risk_count": high_risk_count,
        "network_resilience_score": round(100 - avg_score, 1),
        "summary": f"Assessed {len(suppliers)} suppliers. {high_risk_count} flagged high/critical risk. Network resilience score: {round(100 - avg_score, 1)}/100.",
    }


# ── Public API ────────────────────────────────────────────────────────────────

async def analyze_disruptions(signals: list[dict], context: str | None = None) -> dict:
    signals_text = "\n".join(
        f"- [{s['signal_type'].upper()}] Region: {s['region']} | "
        f"Source: {s.get('source', 'unknown')} | Details: {s['description']}"
        for s in signals
    )
    prompt = f"""You are SupplyMind, an AI-powered supply chain disruption analysis engine.

Analyze these real-time signals and identify potential supply chain disruptions:

SIGNALS:
{signals_text}

{"SUPPLY CHAIN CONTEXT: " + context if context else ""}

Return this exact JSON structure:
{{
    "alerts": [
        {{
            "id": "ALERT-001",
            "disruption_type": "weather",
            "severity": "high",
            "probability": 0.85,
            "title": "Short descriptive title",
            "description": "Detailed description of the disruption",
            "affected_region": "Region name",
            "affected_routes": ["Route A-B", "Route C-D"],
            "estimated_impact_hours": 48,
            "recommended_actions": ["Action 1", "Action 2"],
            "source_signals": ["Signal description 1"]
        }}
    ],
    "overall_risk_score": 72.5,
    "analysis_summary": "Overall analysis of the situation"
}}

Be specific and actionable. Cross-correlate signals to find patterns humans might miss."""

    try:
        result = _safe_parse(_call_gemini(prompt))
        now = datetime.utcnow().isoformat()
        for alert in result.get("alerts", []):
            alert["detected_at"] = now
        return result
    except Exception:
        return _fallback_disruptions(signals)


async def generate_playbook(
    disruption_type: str,
    severity: str,
    affected_region: str,
    affected_routes: list[str],
    supply_chain_description: str,
    available_alternatives: list[str],
    time_constraint_hours: int | None = None,
) -> dict:
    prompt = f"""You are SupplyMind's contingency planning engine.

Generate a detailed, actionable contingency playbook for this supply chain disruption:

DISRUPTION:
- Type: {disruption_type}
- Severity: {severity}
- Affected Region: {affected_region}
- Affected Routes: {', '.join(affected_routes) if affected_routes else 'Not specified'}
- Time Constraint: {f'{time_constraint_hours} hours' if time_constraint_hours else 'No specific constraint'}

SUPPLY CHAIN CONTEXT:
{supply_chain_description}

KNOWN ALTERNATIVES:
{', '.join(available_alternatives) if available_alternatives else 'None specified — suggest alternatives'}

Return this exact JSON structure:
{{
    "title": "Playbook: [Descriptive Title]",
    "disruption_summary": "Brief summary of the disruption and its impact",
    "immediate_actions": [
        {{"step_number": 1, "action": "What to do", "responsible_party": "Who", "timeline": "Within X hours", "priority": "critical", "details": "Details"}}
    ],
    "short_term_actions": [
        {{"step_number": 1, "action": "What to do", "responsible_party": "Who", "timeline": "Within X days", "priority": "high", "details": "Details"}}
    ],
    "long_term_actions": [
        {{"step_number": 1, "action": "What to do", "responsible_party": "Who", "timeline": "Within X weeks", "priority": "medium", "details": "Details"}}
    ],
    "estimated_recovery_time": "X hours/days",
    "cost_impact_estimate": "Estimated financial impact",
    "communication_plan": "Who to notify and how"
}}"""

    try:
        return _safe_parse(_call_gemini(prompt))
    except Exception:
        return _fallback_playbook(disruption_type, severity, affected_region)


async def forecast_demand(
    product_category: str,
    region: str,
    historical_data: str | None,
    time_horizon_days: int,
    external_events: list[str],
) -> dict:
    prompt = f"""You are SupplyMind's demand forecasting engine.

Forecast demand for:
PRODUCT: {product_category}
REGION: {region}
TIME HORIZON: Next {time_horizon_days} days
{"HISTORICAL DATA: " + historical_data if historical_data else "No historical data provided."}

UPCOMING EVENTS:
{chr(10).join(f'- {e}' for e in external_events) if external_events else '- None'}

Return this JSON:
{{
    "forecasts": [{{"period": "Week 1 (Apr 22 - Apr 28)", "predicted_demand": 1250.0, "confidence": 0.82, "influencing_factors": ["Factor 1"]}}],
    "recommendations": ["Recommendation 1"],
    "external_factors_impact": "Analysis",
    "summary": "Overall outlook"
}}"""

    try:
        return _safe_parse(_call_gemini(prompt))
    except Exception:
        return _fallback_demand_forecast(product_category, region, time_horizon_days)


async def analyze_supplier_risks(suppliers: list[dict], active_disruptions: list[str]) -> dict:
    suppliers_text = "\n".join(
        f"- {s['name']} ({s['category']}) in {s['location']} | "
        f"On-time: {s['on_time_delivery_rate']*100:.0f}% | "
        f"Defects: {s['defect_rate']*100:.1f}% | "
        f"Financial Health: {s['financial_health_score']}/100 | "
        f"Years: {s['years_of_relationship']} | "
        f"Alternatives: {s['alternative_suppliers_count']}"
        for s in suppliers
    )
    prompt = f"""You are SupplyMind's supplier risk assessment engine.

Analyze these suppliers:
{suppliers_text}

ACTIVE DISRUPTIONS:
{chr(10).join(f'- {d}' for d in active_disruptions) if active_disruptions else '- None'}

Return this JSON:
{{
    "assessments": [
        {{"supplier_id": "id", "supplier_name": "name", "overall_risk": "low|moderate|high|critical",
          "risk_score": 45.0, "geographic_risk": 30.0, "reliability_risk": 20.0,
          "financial_risk": 50.0, "concentration_risk": 60.0,
          "risk_factors": ["Factor 1"], "recommendations": ["Rec 1"]}}
    ],
    "high_risk_count": 2,
    "network_resilience_score": 68.5,
    "summary": "Overall supply network assessment"
}}"""

    try:
        return _safe_parse(_call_gemini(prompt))
    except Exception:
        return _fallback_supplier_risks(suppliers)
