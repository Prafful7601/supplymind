import { useState, useEffect, useCallback } from "react";
import { LineChart, Line, AreaChart, Area, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from "recharts";
import { AlertTriangle, Activity, Truck, Users, Shield, Map, Zap, ChevronRight, Brain, TrendingUp, Package, Navigation, RefreshCw, Clock, ArrowUpRight, ArrowDownRight, Layers, Radio } from "lucide-react";

const API = "http://localhost:8000";

// ── Theme ─────────────────────────────────────────────
const SEVERITY_COLORS = {
  critical: "#ef4444",
  high: "#f97316",
  medium: "#eab308",
  low: "#22c55e",
};

const RISK_GRADIENT = ["#22c55e", "#84cc16", "#eab308", "#f97316", "#ef4444"];

// ── API Hooks ─────────────────────────────────────────
function useApi(endpoint, autoFetch = false) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchData = useCallback(async (body = null) => {
    setLoading(true);
    setError(null);
    try {
      const opts = body
        ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) }
        : {};
      const res = await fetch(`${API}${endpoint}`, opts);
      if (!res.ok) throw new Error(`API error: ${res.status}`);
      const json = await res.json();
      setData(json);
      return json;
    } catch (e) {
      setError(e.message);
      return null;
    } finally {
      setLoading(false);
    }
  }, [endpoint]);

  useEffect(() => {
    if (autoFetch) fetchData();
  }, [autoFetch, fetchData]);

  return { data, loading, error, fetchData };
}

// ── Components ────────────────────────────────────────

function StatCard({ icon: Icon, label, value, subtext, trend, color = "var(--accent)" }) {
  return (
    <div className="stat-card">
      <div className="stat-icon" style={{ background: `${color}15`, color }}>
        <Icon size={20} />
      </div>
      <div className="stat-content">
        <span className="stat-label">{label}</span>
        <span className="stat-value">{value}</span>
        {subtext && (
          <span className="stat-sub">
            {trend === "up" && <ArrowUpRight size={12} color="#22c55e" />}
            {trend === "down" && <ArrowDownRight size={12} color="#ef4444" />}
            {subtext}
          </span>
        )}
      </div>
    </div>
  );
}

function RiskGauge({ score, size = 120 }) {
  const radius = (size - 16) / 2;
  const circumference = Math.PI * radius;
  const offset = circumference - (score / 100) * circumference;
  const color = score > 75 ? "#ef4444" : score > 50 ? "#f97316" : score > 25 ? "#eab308" : "#22c55e";

  return (
    <div className="risk-gauge">
      <svg width={size} height={size / 2 + 16} viewBox={`0 0 ${size} ${size / 2 + 16}`}>
        <path
          d={`M 8 ${size / 2 + 8} A ${radius} ${radius} 0 0 1 ${size - 8} ${size / 2 + 8}`}
          fill="none" stroke="var(--border)" strokeWidth="8" strokeLinecap="round"
        />
        <path
          d={`M 8 ${size / 2 + 8} A ${radius} ${radius} 0 0 1 ${size - 8} ${size / 2 + 8}`}
          fill="none" stroke={color} strokeWidth="8" strokeLinecap="round"
          strokeDasharray={circumference} strokeDashoffset={offset}
          style={{ transition: "stroke-dashoffset 1s ease, stroke 0.5s ease" }}
        />
      </svg>
      <div className="gauge-value" style={{ color }}>
        {score.toFixed(0)}
        <span className="gauge-unit">/100</span>
      </div>
    </div>
  );
}

function AlertCard({ alert }) {
  const severityColor = SEVERITY_COLORS[alert.severity] || "#888";
  return (
    <div className="alert-card" style={{ borderLeftColor: severityColor }}>
      <div className="alert-header">
        <div className="alert-badge" style={{ background: `${severityColor}18`, color: severityColor }}>
          <AlertTriangle size={12} />
          {alert.severity.toUpperCase()}
        </div>
        <span className="alert-prob">{(alert.probability * 100).toFixed(0)}% probability</span>
      </div>
      <h4 className="alert-title">{alert.title}</h4>
      <p className="alert-desc">{alert.description}</p>
      <div className="alert-meta">
        <span><Map size={12} /> {alert.affected_region}</span>
        {alert.estimated_impact_hours && (
          <span><Clock size={12} /> ~{alert.estimated_impact_hours}h impact</span>
        )}
      </div>
      {alert.recommended_actions?.length > 0 && (
        <div className="alert-actions">
          {alert.recommended_actions.slice(0, 2).map((a, i) => (
            <div key={i} className="action-chip"><ChevronRight size={10} />{a}</div>
          ))}
        </div>
      )}
    </div>
  );
}

function SupplierCard({ supplier }) {
  const riskColor = SEVERITY_COLORS[supplier.overall_risk === "moderate" ? "medium" : supplier.overall_risk] || "#888";
  return (
    <div className="supplier-card">
      <div className="supplier-header">
        <h4>{supplier.supplier_name}</h4>
        <div className="risk-badge" style={{ background: `${riskColor}18`, color: riskColor }}>
          {supplier.overall_risk}
        </div>
      </div>
      <div className="risk-bars">
        {[
          { label: "Geographic", value: supplier.geographic_risk },
          { label: "Reliability", value: supplier.reliability_risk },
          { label: "Financial", value: supplier.financial_risk },
          { label: "Concentration", value: supplier.concentration_risk },
        ].map((r) => (
          <div key={r.label} className="risk-bar-row">
            <span className="risk-bar-label">{r.label}</span>
            <div className="risk-bar-track">
              <div
                className="risk-bar-fill"
                style={{
                  width: `${r.value}%`,
                  background: r.value > 70 ? "#ef4444" : r.value > 40 ? "#f97316" : "#22c55e",
                }}
              />
            </div>
            <span className="risk-bar-value">{r.value.toFixed(0)}</span>
          </div>
        ))}
      </div>
      {supplier.risk_factors?.length > 0 && (
        <div className="risk-factors">
          {supplier.risk_factors.slice(0, 2).map((f, i) => (
            <span key={i} className="factor-tag">{f}</span>
          ))}
        </div>
      )}
    </div>
  );
}

function RouteCard({ route, recommended = false }) {
  const riskColor = route.risk_score > 60 ? "#ef4444" : route.risk_score > 30 ? "#f97316" : "#22c55e";
  return (
    <div className={`route-card ${recommended ? "recommended" : ""}`}>
      {recommended && <div className="rec-badge">RECOMMENDED</div>}
      <div className="route-header">
        <h4>{route.name}</h4>
        <div className="route-risk" style={{ color: riskColor }}>
          <Shield size={14} /> {route.risk_score.toFixed(0)}
        </div>
      </div>
      <p className="route-summary">{route.route_summary}</p>
      <div className="route-stats">
        <div><Navigation size={14} /> {route.distance_km} km</div>
        <div><Clock size={14} /> {route.duration_hours.toFixed(1)} hrs</div>
        <div><Package size={14} /> ₹{route.estimated_cost.toLocaleString()}</div>
      </div>
    </div>
  );
}

function PlaybookStep({ step }) {
  const prioColor = SEVERITY_COLORS[step.priority] || "#888";
  return (
    <div className="pb-step">
      <div className="pb-step-num" style={{ background: `${prioColor}18`, color: prioColor }}>
        {step.step_number}
      </div>
      <div className="pb-step-content">
        <h5>{step.action}</h5>
        <p>{step.details}</p>
        <div className="pb-step-meta">
          <span>{step.responsible_party}</span>
          <span><Clock size={11} /> {step.timeline}</span>
        </div>
      </div>
    </div>
  );
}

function LoadingPulse({ text = "Analyzing..." }) {
  return (
    <div className="loading-pulse">
      <div className="pulse-rings">
        <div className="pulse-ring r1" />
        <div className="pulse-ring r2" />
        <div className="pulse-ring r3" />
        <Brain size={24} />
      </div>
      <span>{text}</span>
    </div>
  );
}

function EmptyState({ icon: Icon, text, action, onAction }) {
  return (
    <div className="empty-state">
      <Icon size={32} strokeWidth={1.5} />
      <p>{text}</p>
      {action && <button className="btn-primary" onClick={onAction}>{action}</button>}
    </div>
  );
}

// ── Sections ──────────────────────────────────────────

function DashboardSection({ stats }) {
  const riskHistory = [
    { day: "Mon", score: 45 }, { day: "Tue", score: 52 }, { day: "Wed", score: 48 },
    { day: "Thu", score: 61 }, { day: "Fri", score: 58 }, { day: "Sat", score: 67 }, { day: "Sun", score: 64 },
  ];

  return (
    <div className="section">
      <div className="stats-grid">
        <StatCard icon={AlertTriangle} label="Active Alerts" value={stats.active_alerts} subtext="2 critical" color="#ef4444" />
        <StatCard icon={Truck} label="Routes Monitored" value={stats.routes_monitored} subtext="+3 this week" trend="up" color="#3b82f6" />
        <StatCard icon={Users} label="Suppliers Tracked" value={stats.suppliers_tracked} subtext="5 high risk" color="#8b5cf6" />
        <StatCard icon={Shield} label="Disruptions Prevented" value={stats.disruptions_prevented_this_month} subtext="this month" trend="up" color="#22c55e" />
      </div>

      <div className="dashboard-grid">
        <div className="card risk-overview">
          <h3>Network Risk Score</h3>
          <RiskGauge score={stats.overall_risk_score} size={180} />
          <p className="risk-label">
            {stats.overall_risk_score > 70 ? "High Risk — Immediate attention needed" :
             stats.overall_risk_score > 40 ? "Moderate Risk — Monitor closely" :
             "Low Risk — Network stable"}
          </p>
        </div>

        <div className="card">
          <h3>Risk Trend (7 Days)</h3>
          <ResponsiveContainer width="100%" height={200}>
            <AreaChart data={riskHistory}>
              <defs>
                <linearGradient id="riskGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor="#f97316" stopOpacity={0.3} />
                  <stop offset="100%" stopColor="#f97316" stopOpacity={0} />
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
              <XAxis dataKey="day" tick={{ fontSize: 12, fill: "var(--text-muted)" }} />
              <YAxis domain={[0, 100]} tick={{ fontSize: 12, fill: "var(--text-muted)" }} />
              <Tooltip contentStyle={{ background: "var(--card)", border: "1px solid var(--border)", borderRadius: 8 }} />
              <Area type="monotone" dataKey="score" stroke="#f97316" fill="url(#riskGrad)" strokeWidth={2} />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        <div className="card">
          <h3>Top Risk Regions</h3>
          <div className="region-list">
            {stats.top_risk_regions.map((r, i) => (
              <div key={i} className="region-row">
                <div className="region-info">
                  <span className="region-name">{r.region}</span>
                  <span className="region-type">{r.type.replace("_", " ")}</span>
                </div>
                <div className="region-bar-wrap">
                  <div className="region-bar" style={{
                    width: `${r.risk}%`,
                    background: r.risk > 70 ? "#ef4444" : r.risk > 50 ? "#f97316" : r.risk > 30 ? "#eab308" : "#22c55e",
                  }} />
                </div>
                <span className="region-score">{r.risk}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="card savings-card">
          <h3>Cost Savings</h3>
          <div className="savings-value">
            <TrendingUp size={28} color="#22c55e" />
            <span>₹{(stats.cost_savings_estimate / 100000).toFixed(1)}L</span>
          </div>
          <p className="savings-sub">Estimated savings from predictive rerouting this month</p>
        </div>
      </div>
    </div>
  );
}

function DisruptionsSection() {
  const { data, loading, error, fetchData } = useApi("/disruptions/demo");

  return (
    <div className="section">
      <div className="section-header">
        <div>
          <h2><Radio size={20} /> Disruption Radar</h2>
          <p>Multi-signal disruption detection powered by Gemini</p>
        </div>
        <button className="btn-primary" onClick={() => fetchData()} disabled={loading}>
          <Zap size={14} /> {loading ? "Analyzing..." : "Run Demo Analysis"}
        </button>
      </div>

      {loading && <LoadingPulse text="Gemini is correlating signals across weather, port, news, and traffic data..." />}
      {error && <div className="error-msg">Error: {error}</div>}

      {data && (
        <>
          <div className="analysis-bar">
            <div className="analysis-score">
              <span>Overall Risk:</span>
              <strong style={{ color: data.overall_risk_score > 70 ? "#ef4444" : "#f97316" }}>
                {data.overall_risk_score.toFixed(0)}/100
              </strong>
            </div>
            <p className="analysis-summary">{data.analysis_summary}</p>
          </div>
          <div className="alerts-grid">
            {data.alerts?.map((a, i) => <AlertCard key={i} alert={a} />)}
          </div>
        </>
      )}

      {!data && !loading && (
        <EmptyState icon={Radio} text="Run the demo to see Gemini analyze 5 live signals and detect supply chain threats" action="Run Analysis" onAction={() => fetchData()} />
      )}
    </div>
  );
}

function RoutesSection() {
  const { data, loading, error, fetchData } = useApi("/routes/demo");

  return (
    <div className="section">
      <div className="section-header">
        <div>
          <h2><Navigation size={20} /> Smart Rerouting</h2>
          <p>AI-optimized route alternatives avoiding disruption zones</p>
        </div>
        <button className="btn-primary" onClick={() => fetchData()} disabled={loading}>
          <Map size={14} /> {loading ? "Optimizing..." : "Demo: Mumbai → Delhi"}
        </button>
      </div>

      {loading && <LoadingPulse text="Calculating optimal routes via Google Maps..." />}
      {error && <div className="error-msg">Error: {error}</div>}

      {data && (
        <>
          <p className="route-analysis">{data.analysis}</p>
          <div className="routes-grid">
            {data.recommended_route && <RouteCard route={data.recommended_route} recommended />}
            {data.alternatives?.map((r, i) => <RouteCard key={i} route={r} />)}
          </div>
          {data.disruptions_avoided?.length > 0 && (
            <div className="avoided-list">
              <strong>Disruptions avoided:</strong>
              {data.disruptions_avoided.map((d, i) => (
                <span key={i} className="avoided-tag">{d}</span>
              ))}
            </div>
          )}
        </>
      )}

      {!data && !loading && (
        <EmptyState icon={Navigation} text="Demo route optimization from Mumbai to Delhi, avoiding flood and protest zones" action="Optimize Routes" onAction={() => fetchData()} />
      )}
    </div>
  );
}

function SuppliersSection() {
  const { data, loading, error, fetchData } = useApi("/suppliers/demo");

  return (
    <div className="section">
      <div className="section-header">
        <div>
          <h2><Users size={20} /> Supplier Risk</h2>
          <p>AI-powered supplier network health assessment</p>
        </div>
        <button className="btn-primary" onClick={() => fetchData()} disabled={loading}>
          <Shield size={14} /> {loading ? "Assessing..." : "Run Risk Assessment"}
        </button>
      </div>

      {loading && <LoadingPulse text="Gemini is analyzing 5 suppliers against 3 active disruptions..." />}
      {error && <div className="error-msg">Error: {error}</div>}

      {data && (
        <>
          <div className="supplier-overview">
            <div className="so-stat">
              <span className="so-label">Network Resilience</span>
              <span className="so-value" style={{ color: data.network_resilience_score > 60 ? "#22c55e" : "#f97316" }}>
                {data.network_resilience_score?.toFixed(0)}/100
              </span>
            </div>
            <div className="so-stat">
              <span className="so-label">High Risk Suppliers</span>
              <span className="so-value" style={{ color: "#ef4444" }}>{data.high_risk_count}</span>
            </div>
            <p className="so-summary">{data.summary}</p>
          </div>
          <div className="suppliers-grid">
            {data.assessments?.map((s, i) => <SupplierCard key={i} supplier={s} />)}
          </div>
        </>
      )}

      {!data && !loading && (
        <EmptyState icon={Users} text="Assess risk across your supplier network with AI-powered analysis" action="Assess Suppliers" onAction={() => fetchData()} />
      )}
    </div>
  );
}

function PlaybooksSection() {
  const { data, loading, error, fetchData } = useApi("/playbooks/demo");

  return (
    <div className="section">
      <div className="section-header">
        <div>
          <h2><Brain size={20} /> Contingency Playbooks</h2>
          <p>AI-generated step-by-step response plans</p>
        </div>
        <button className="btn-primary" onClick={() => fetchData()} disabled={loading}>
          <Zap size={14} /> {loading ? "Generating..." : "Generate Demo Playbook"}
        </button>
      </div>

      {loading && <LoadingPulse text="Gemini is creating a detailed contingency plan for the flooding scenario..." />}
      {error && <div className="error-msg">Error: {error}</div>}

      {data && (
        <div className="playbook">
          <div className="pb-header">
            <h3>{data.title}</h3>
            <p>{data.disruption_summary}</p>
            <div className="pb-meta-row">
              <span className="pb-meta"><Clock size={13} /> Recovery: {data.estimated_recovery_time}</span>
              <span className="pb-meta"><TrendingUp size={13} /> {data.cost_impact_estimate}</span>
            </div>
          </div>

          {[
            { title: "Immediate Actions", steps: data.immediate_actions, color: "#ef4444" },
            { title: "Short-Term Actions", steps: data.short_term_actions, color: "#f97316" },
            { title: "Long-Term Actions", steps: data.long_term_actions, color: "#3b82f6" },
          ].map(({ title, steps, color }) => steps?.length > 0 && (
            <div key={title} className="pb-section">
              <h4 style={{ color }}>{title}</h4>
              {steps.map((s, i) => <PlaybookStep key={i} step={s} />)}
            </div>
          ))}

          {data.communication_plan && (
            <div className="pb-comms">
              <h4>Communication Plan</h4>
              <p>{data.communication_plan}</p>
            </div>
          )}
        </div>
      )}

      {!data && !loading && (
        <EmptyState icon={Brain} text="Generate a detailed contingency playbook for a flooding disruption scenario" action="Generate Playbook" onAction={() => fetchData()} />
      )}
    </div>
  );
}

function ForecastSection() {
  const { data, loading, error, fetchData } = useApi("/forecast/demo");

  return (
    <div className="section">
      <div className="section-header">
        <div>
          <h2><TrendingUp size={20} /> Demand Forecast</h2>
          <p>AI-powered demand prediction with external signal correlation</p>
        </div>
        <button className="btn-primary" onClick={() => fetchData()} disabled={loading}>
          <Zap size={14} /> {loading ? "Forecasting..." : "Run Demo Forecast"}
        </button>
      </div>

      {loading && <LoadingPulse text="Gemini is correlating sales data with IPL, heatwaves, Eid, and elections..." />}
      {error && <div className="error-msg">Error: {error}</div>}

      {data && (
        <>
          <p className="forecast-summary">{data.summary}</p>

          {data.forecasts?.length > 0 && (
            <div className="card">
              <h3>Predicted Demand</h3>
              <ResponsiveContainer width="100%" height={280}>
                <BarChart data={data.forecasts}>
                  <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
                  <XAxis dataKey="period" tick={{ fontSize: 11, fill: "var(--text-muted)" }} angle={-15} textAnchor="end" height={60} />
                  <YAxis tick={{ fontSize: 12, fill: "var(--text-muted)" }} />
                  <Tooltip contentStyle={{ background: "var(--card)", border: "1px solid var(--border)", borderRadius: 8 }} />
                  <Bar dataKey="predicted_demand" fill="var(--accent)" radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          )}

          <div className="forecast-details">
            <div className="card">
              <h3>External Factors Impact</h3>
              <p>{data.external_factors_impact}</p>
            </div>
            <div className="card">
              <h3>Recommendations</h3>
              <ul className="rec-list">
                {data.recommendations?.map((r, i) => (
                  <li key={i}><ChevronRight size={14} color="var(--accent)" />{r}</li>
                ))}
              </ul>
            </div>
          </div>
        </>
      )}

      {!data && !loading && (
        <EmptyState icon={TrendingUp} text="Forecast FMCG demand in North India with IPL, heatwave, and festival signals" action="Run Forecast" onAction={() => fetchData()} />
      )}
    </div>
  );
}

// ── Main App ──────────────────────────────────────────

const NAV_ITEMS = [
  { id: "dashboard", label: "Dashboard", icon: Activity },
  { id: "disruptions", label: "Disruption Radar", icon: Radio },
  { id: "routes", label: "Smart Rerouting", icon: Navigation },
  { id: "suppliers", label: "Supplier Risk", icon: Users },
  { id: "playbooks", label: "Playbooks", icon: Brain },
  { id: "forecast", label: "Demand Forecast", icon: TrendingUp },
];

export default function App() {
  const [activeTab, setActiveTab] = useState("dashboard");
  const { data: stats } = useApi("/dashboard/stats", true);

  return (
    <>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&family=JetBrains+Mono:wght@400;500&display=swap');

        :root {
          --bg: #0a0e17;
          --bg-secondary: #0f1420;
          --card: #141926;
          --card-hover: #1a2030;
          --border: #1e2a3a;
          --text: #e2e8f0;
          --text-muted: #64748b;
          --accent: #3b82f6;
          --accent-glow: rgba(59, 130, 246, 0.15);
          --font: 'DM Sans', sans-serif;
          --mono: 'JetBrains Mono', monospace;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: var(--font); background: var(--bg); color: var(--text); overflow-x: hidden; }

        .app { display: flex; min-height: 100vh; }

        /* ── Sidebar ── */
        .sidebar {
          width: 240px; background: var(--bg-secondary); border-right: 1px solid var(--border);
          display: flex; flex-direction: column; position: fixed; height: 100vh; z-index: 10;
        }
        .logo {
          padding: 24px 20px; border-bottom: 1px solid var(--border);
          display: flex; align-items: center; gap: 12px;
        }
        .logo-icon {
          width: 36px; height: 36px; border-radius: 10px;
          background: linear-gradient(135deg, #3b82f6, #8b5cf6);
          display: flex; align-items: center; justify-content: center;
        }
        .logo-text { font-size: 18px; font-weight: 700; letter-spacing: -0.5px; }
        .logo-sub { font-size: 10px; color: var(--text-muted); text-transform: uppercase; letter-spacing: 1.5px; font-weight: 500; }

        .nav { flex: 1; padding: 12px 8px; display: flex; flex-direction: column; gap: 2px; }
        .nav-item {
          display: flex; align-items: center; gap: 12px; padding: 10px 12px;
          border-radius: 8px; cursor: pointer; transition: all 0.15s;
          color: var(--text-muted); font-size: 13px; font-weight: 500; border: none; background: none; width: 100%; text-align: left;
        }
        .nav-item:hover { background: var(--card); color: var(--text); }
        .nav-item.active {
          background: var(--accent-glow); color: var(--accent);
          box-shadow: inset 3px 0 0 var(--accent);
        }

        .sidebar-footer {
          padding: 16px 20px; border-top: 1px solid var(--border);
          font-size: 11px; color: var(--text-muted);
        }

        /* ── Main Content ── */
        .main { flex: 1; margin-left: 240px; }
        .topbar {
          height: 56px; border-bottom: 1px solid var(--border); display: flex;
          align-items: center; justify-content: space-between; padding: 0 28px;
          background: var(--bg-secondary); position: sticky; top: 0; z-index: 5;
          backdrop-filter: blur(12px);
        }
        .topbar h1 { font-size: 15px; font-weight: 600; }
        .topbar-right { display: flex; align-items: center; gap: 16px; }
        .status-dot { width: 8px; height: 8px; border-radius: 50%; background: #22c55e; animation: pulse-dot 2s infinite; }
        @keyframes pulse-dot { 0%, 100% { opacity: 1; } 50% { opacity: 0.4; } }

        .content { padding: 24px 28px; max-width: 1400px; }

        /* ── Section ── */
        .section { margin-bottom: 32px; }
        .section-header {
          display: flex; justify-content: space-between; align-items: flex-start;
          margin-bottom: 20px; flex-wrap: wrap; gap: 12px;
        }
        .section-header h2 { font-size: 20px; font-weight: 700; display: flex; align-items: center; gap: 8px; }
        .section-header p { font-size: 13px; color: var(--text-muted); margin-top: 4px; }

        /* ── Cards ── */
        .card {
          background: var(--card); border: 1px solid var(--border); border-radius: 12px;
          padding: 20px; transition: border-color 0.2s;
        }
        .card:hover { border-color: #2a3a4a; }
        .card h3 { font-size: 14px; font-weight: 600; margin-bottom: 16px; color: var(--text-muted); }

        /* ── Stats Grid ── */
        .stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 20px; }
        .stat-card {
          background: var(--card); border: 1px solid var(--border); border-radius: 12px;
          padding: 16px; display: flex; align-items: center; gap: 14px;
        }
        .stat-icon { width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
        .stat-label { font-size: 12px; color: var(--text-muted); display: block; }
        .stat-value { font-size: 24px; font-weight: 700; display: block; margin-top: 2px; letter-spacing: -1px; }
        .stat-sub { font-size: 11px; color: var(--text-muted); display: flex; align-items: center; gap: 4px; margin-top: 2px; }

        /* ── Dashboard Grid ── */
        .dashboard-grid { display: grid; grid-template-columns: 280px 1fr 1fr 200px; gap: 16px; }
        .risk-overview { display: flex; flex-direction: column; align-items: center; justify-content: center; }
        .risk-gauge { position: relative; display: flex; flex-direction: column; align-items: center; }
        .gauge-value { font-size: 36px; font-weight: 800; letter-spacing: -2px; margin-top: -24px; }
        .gauge-unit { font-size: 16px; font-weight: 400; color: var(--text-muted); }
        .risk-label { font-size: 12px; color: var(--text-muted); text-align: center; margin-top: 8px; }

        .region-list { display: flex; flex-direction: column; gap: 12px; }
        .region-row { display: flex; align-items: center; gap: 12px; }
        .region-info { min-width: 130px; }
        .region-name { font-size: 13px; font-weight: 500; display: block; }
        .region-type { font-size: 11px; color: var(--text-muted); text-transform: capitalize; }
        .region-bar-wrap { flex: 1; height: 6px; background: var(--border); border-radius: 3px; overflow: hidden; }
        .region-bar { height: 100%; border-radius: 3px; transition: width 1s ease; }
        .region-score { font-size: 13px; font-weight: 600; font-family: var(--mono); min-width: 28px; text-align: right; }

        .savings-card { display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
        .savings-value { display: flex; align-items: center; gap: 8px; }
        .savings-value span { font-size: 28px; font-weight: 800; color: #22c55e; letter-spacing: -1px; }
        .savings-sub { font-size: 12px; color: var(--text-muted); margin-top: 8px; }

        /* ── Alerts ── */
        .analysis-bar {
          background: var(--card); border: 1px solid var(--border); border-radius: 12px;
          padding: 16px 20px; margin-bottom: 16px; display: flex; align-items: center; gap: 20px;
        }
        .analysis-score { font-size: 14px; display: flex; align-items: center; gap: 8px; white-space: nowrap; }
        .analysis-score strong { font-size: 20px; }
        .analysis-summary { font-size: 13px; color: var(--text-muted); }

        .alerts-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 16px; }
        .alert-card {
          background: var(--card); border: 1px solid var(--border); border-radius: 12px;
          padding: 16px; border-left: 3px solid;
        }
        .alert-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
        .alert-badge {
          display: flex; align-items: center; gap: 6px;
          font-size: 10px; font-weight: 700; letter-spacing: 0.5px;
          padding: 3px 8px; border-radius: 4px;
        }
        .alert-prob { font-size: 12px; font-family: var(--mono); color: var(--text-muted); }
        .alert-title { font-size: 14px; font-weight: 600; margin-bottom: 6px; }
        .alert-desc { font-size: 12px; color: var(--text-muted); line-height: 1.5; margin-bottom: 10px; }
        .alert-meta { display: flex; gap: 16px; font-size: 11px; color: var(--text-muted); margin-bottom: 10px; }
        .alert-meta span { display: flex; align-items: center; gap: 4px; }
        .alert-actions { display: flex; flex-direction: column; gap: 4px; }
        .action-chip {
          font-size: 11px; color: var(--accent); display: flex; align-items: center; gap: 4px;
          padding: 4px 0;
        }

        /* ── Routes ── */
        .route-analysis { font-size: 13px; color: var(--text-muted); margin-bottom: 16px; background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px; }
        .routes-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
        .route-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; position: relative; }
        .route-card.recommended { border-color: var(--accent); box-shadow: 0 0 20px var(--accent-glow); }
        .rec-badge { position: absolute; top: -8px; right: 12px; background: var(--accent); color: #fff; font-size: 9px; font-weight: 700; padding: 2px 8px; border-radius: 4px; letter-spacing: 0.5px; }
        .route-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
        .route-header h4 { font-size: 15px; font-weight: 600; }
        .route-risk { display: flex; align-items: center; gap: 4px; font-size: 13px; font-weight: 600; }
        .route-summary { font-size: 12px; color: var(--text-muted); margin-bottom: 12px; }
        .route-stats { display: flex; gap: 16px; font-size: 12px; color: var(--text-muted); }
        .route-stats div { display: flex; align-items: center; gap: 4px; }
        .avoided-list { margin-top: 16px; font-size: 13px; display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
        .avoided-tag { background: #22c55e18; color: #22c55e; font-size: 11px; padding: 3px 10px; border-radius: 20px; }

        /* ── Suppliers ── */
        .supplier-overview {
          background: var(--card); border: 1px solid var(--border); border-radius: 12px;
          padding: 16px 20px; margin-bottom: 16px; display: flex; align-items: center; gap: 24px; flex-wrap: wrap;
        }
        .so-stat { }
        .so-label { font-size: 12px; color: var(--text-muted); display: block; }
        .so-value { font-size: 24px; font-weight: 700; }
        .so-summary { font-size: 13px; color: var(--text-muted); flex: 1; min-width: 200px; }

        .suppliers-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
        .supplier-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }
        .supplier-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
        .supplier-header h4 { font-size: 14px; font-weight: 600; }
        .risk-badge { font-size: 10px; font-weight: 700; text-transform: uppercase; padding: 3px 8px; border-radius: 4px; letter-spacing: 0.5px; }

        .risk-bars { display: flex; flex-direction: column; gap: 8px; }
        .risk-bar-row { display: flex; align-items: center; gap: 8px; }
        .risk-bar-label { font-size: 11px; color: var(--text-muted); min-width: 85px; }
        .risk-bar-track { flex: 1; height: 5px; background: var(--border); border-radius: 3px; overflow: hidden; }
        .risk-bar-fill { height: 100%; border-radius: 3px; transition: width 0.8s ease; }
        .risk-bar-value { font-size: 11px; font-family: var(--mono); min-width: 24px; text-align: right; }

        .risk-factors { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 12px; }
        .factor-tag { font-size: 10px; background: var(--bg); padding: 3px 8px; border-radius: 4px; color: var(--text-muted); }

        /* ── Playbooks ── */
        .playbook { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 24px; }
        .pb-header { margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--border); }
        .pb-header h3 { font-size: 18px; font-weight: 700; margin-bottom: 8px; color: var(--text); }
        .pb-header p { font-size: 13px; color: var(--text-muted); line-height: 1.5; }
        .pb-meta-row { display: flex; gap: 20px; margin-top: 12px; }
        .pb-meta { font-size: 12px; color: var(--text-muted); display: flex; align-items: center; gap: 4px; }

        .pb-section { margin-bottom: 24px; }
        .pb-section h4 { font-size: 14px; font-weight: 700; margin-bottom: 12px; text-transform: uppercase; letter-spacing: 0.5px; }

        .pb-step { display: flex; gap: 12px; margin-bottom: 12px; }
        .pb-step-num {
          width: 28px; height: 28px; border-radius: 8px; display: flex; align-items: center;
          justify-content: center; font-size: 12px; font-weight: 700; flex-shrink: 0;
        }
        .pb-step-content { flex: 1; }
        .pb-step-content h5 { font-size: 13px; font-weight: 600; margin-bottom: 4px; }
        .pb-step-content p { font-size: 12px; color: var(--text-muted); line-height: 1.5; }
        .pb-step-meta { display: flex; gap: 16px; margin-top: 6px; font-size: 11px; color: var(--text-muted); }
        .pb-step-meta span { display: flex; align-items: center; gap: 4px; }

        .pb-comms { background: var(--bg); border-radius: 8px; padding: 14px; margin-top: 16px; }
        .pb-comms h4 { font-size: 13px; font-weight: 600; margin-bottom: 8px; color: var(--accent); }
        .pb-comms p { font-size: 12px; color: var(--text-muted); line-height: 1.5; }

        /* ── Forecast ── */
        .forecast-summary { font-size: 13px; color: var(--text-muted); background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px; margin-bottom: 16px; line-height: 1.6; }
        .forecast-details { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 16px; }
        .forecast-details p { font-size: 13px; color: var(--text-muted); line-height: 1.6; }
        .rec-list { list-style: none; display: flex; flex-direction: column; gap: 8px; }
        .rec-list li { font-size: 13px; color: var(--text-muted); display: flex; align-items: flex-start; gap: 8px; line-height: 1.5; }

        /* ── Buttons ── */
        .btn-primary {
          background: var(--accent); color: #fff; border: none; border-radius: 8px;
          padding: 9px 16px; font-size: 13px; font-weight: 600; cursor: pointer;
          display: flex; align-items: center; gap: 6px; transition: all 0.15s;
          font-family: var(--font);
        }
        .btn-primary:hover { background: #2563eb; transform: translateY(-1px); box-shadow: 0 4px 12px var(--accent-glow); }
        .btn-primary:disabled { opacity: 0.6; cursor: not-allowed; transform: none; }

        /* ── Loading ── */
        .loading-pulse {
          display: flex; flex-direction: column; align-items: center; justify-content: center;
          padding: 48px; gap: 20px; color: var(--text-muted); font-size: 14px;
        }
        .pulse-rings { position: relative; width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; color: var(--accent); }
        .pulse-ring {
          position: absolute; border: 2px solid var(--accent); border-radius: 50%;
          animation: pulse-expand 2s ease-out infinite;
        }
        .r1 { width: 40px; height: 40px; animation-delay: 0s; }
        .r2 { width: 40px; height: 40px; animation-delay: 0.5s; }
        .r3 { width: 40px; height: 40px; animation-delay: 1s; }
        @keyframes pulse-expand { 0% { transform: scale(1); opacity: 0.6; } 100% { transform: scale(2.5); opacity: 0; } }

        /* ── Empty State ── */
        .empty-state {
          display: flex; flex-direction: column; align-items: center; justify-content: center;
          padding: 60px; gap: 16px; color: var(--text-muted); text-align: center;
          background: var(--card); border: 1px dashed var(--border); border-radius: 12px;
        }
        .empty-state p { font-size: 14px; max-width: 400px; line-height: 1.5; }

        .error-msg { background: #ef444418; color: #ef4444; padding: 12px 16px; border-radius: 8px; font-size: 13px; margin-bottom: 16px; }

        /* ── Responsive ── */
        @media (max-width: 1200px) {
          .dashboard-grid { grid-template-columns: 1fr 1fr; }
          .stats-grid { grid-template-columns: repeat(2, 1fr); }
        }
        @media (max-width: 768px) {
          .sidebar { display: none; }
          .main { margin-left: 0; }
          .stats-grid { grid-template-columns: 1fr; }
          .dashboard-grid { grid-template-columns: 1fr; }
          .forecast-details { grid-template-columns: 1fr; }
        }
      `}</style>

      <div className="app">
        <aside className="sidebar">
          <div className="logo">
            <div className="logo-icon"><Layers size={20} color="#fff" /></div>
            <div>
              <div className="logo-text">SupplyMind</div>
              <div className="logo-sub">AI Resilience Engine</div>
            </div>
          </div>
          <nav className="nav">
            {NAV_ITEMS.map(({ id, label, icon: Icon }) => (
              <button key={id} className={`nav-item ${activeTab === id ? "active" : ""}`} onClick={() => setActiveTab(id)}>
                <Icon size={16} /> {label}
              </button>
            ))}
          </nav>
          <div className="sidebar-footer">
            Powered by Google Gemini + Cloud<br />
            Solution Challenge 2026
          </div>
        </aside>

        <main className="main">
          <div className="topbar">
            <h1>{NAV_ITEMS.find(n => n.id === activeTab)?.label}</h1>
            <div className="topbar-right">
              <div className="status-dot" title="System operational" />
              <span style={{ fontSize: 12, color: "var(--text-muted)" }}>Live</span>
            </div>
          </div>
          <div className="content">
            {activeTab === "dashboard" && stats && <DashboardSection stats={stats} />}
            {activeTab === "disruptions" && <DisruptionsSection />}
            {activeTab === "routes" && <RoutesSection />}
            {activeTab === "suppliers" && <SuppliersSection />}
            {activeTab === "playbooks" && <PlaybooksSection />}
            {activeTab === "forecast" && <ForecastSection />}
          </div>
        </main>
      </div>
    </>
  );
}
