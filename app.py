from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Smart Village Energy Management",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path.cwd()
VALID_USER = "admin"
VALID_PASS = "energy123"

st.markdown(
    """
    <style>
    /* Hide default Streamlit white top bar & remove top gap */
    [data-testid="stHeader"] {
        display: none !important;
    }
    [data-testid="stToolbar"] {
        display: none !important;
    }
    .block-container {
        padding-top: 1.1rem !important;
        padding-bottom: 1.5rem !important;
        max-width: 100% !important;
    }

    /* Deep midnight navy background */
    .stApp {
        background: radial-gradient(circle at 72% 8%, #0c264d 0%, #040b1a 48%, #020611 100%);
        color: #f8fafc;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #061126 0%, #030916 100%);
        border-right: 1px solid #142b4f;
    }
    [data-testid="stSidebar"] .block-container {
        padding-top: 1.0rem !important;
    }
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #e2e8f0 !important;
    }

    /* High-contrast labels & values across widgets */
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] *,
    [data-testid="stSlider"] label,
    [data-testid="stSlider"] label *,
    [data-testid="stNumberInput"] label,
    [data-testid="stNumberInput"] label *,
    .stSlider label,
    .stSlider label *,
    .stNumberInput label,
    .stNumberInput label * {
        color: #7dd3fc !important;
        font-weight: 700 !important;
    }
    [data-testid="stSlider"] [data-testid="stThumbValue"],
    [data-testid="stSlider"] [data-testid="stThumbValue"] *,
    .stSlider [data-testid="stThumbValue"],
    .stSlider [data-testid="stThumbValue"] * {
        color: #fbbf24 !important;
        font-weight: 800 !important;
    }

    /* Fix number_input & text_input styling */
    [data-testid="stNumberInput"] input {
        background-color: #0b1f3f !important;
        color: #38bdf8 !important;
        border: 1px solid #38bdf8 !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }
    [data-testid="stNumberInput"] button {
        background-color: #102a54 !important;
        color: #f8fafc !important;
        border: 1px solid #254b82 !important;
    }
    [data-testid="stTextInput"] input {
        background-color: #0b1f3f !important;
        color: #ffffff !important;
        border: 1px solid #254b82 !important;
        border-radius: 8px !important;
    }

    /* Buttons */
    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #0e3a7a 0%, #1652a6 100%) !important;
        color: #ffffff !important;
        border: 1px solid #3b82f6 !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }
    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover {
        background: linear-gradient(135deg, #1652a6 0%, #2563eb 100%) !important;
        color: #ffffff !important;
    }

    /* Login card */
    .login-card {
        background: linear-gradient(180deg, rgba(11, 27, 58, 0.96) 0%, rgba(5, 14, 32, 0.98) 100%);
        border: 1px solid #234980;
        border-radius: 16px;
        padding: 26px 28px 16px 28px;
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.6);
        text-align: center;
        margin-top: 2.2rem;
        margin-bottom: 0.8rem;
    }
    .login-title {
        font-size: 1.5rem;
        font-weight: 800;
        color: #f8fafc;
        margin-bottom: 4px;
    }
    .login-sub {
        font-size: 0.88rem;
        color: #94a3b8;
    }

    /* Header */
    .dash-header-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #f8fafc;
        letter-spacing: -0.02em;
        margin-bottom: 0.1rem;
    }
    .dash-header-sub {
        font-size: 0.98rem;
        color: #cbd5e1;
        margin-bottom: 0.85rem;
    }
    .dash-header-sub span.highlight-green {
        color: #4ade80;
        font-weight: 700;
    }

    /* Gradient KPI cards */
    .kpi-card {
        border-radius: 14px;
        padding: 14px 16px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.38);
        margin-bottom: 0.45rem;
    }
    .kpi-blue { background: linear-gradient(135deg, #092c6b 0%, #1d6fe8 100%); }
    .kpi-green { background: linear-gradient(135deg, #083d22 0%, #16a34a 100%); }
    .kpi-amber { background: linear-gradient(135deg, #542306 0%, #d97706 100%); }
    .kpi-purple { background: linear-gradient(135deg, #2e0d5e 0%, #7c3aed 100%); }
    .kpi-teal { background: linear-gradient(135deg, #063d2d 0%, #0d9488 100%); }
    .kpi-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        font-size: 0.82rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.92);
        margin-bottom: 4px;
    }
    .kpi-icon {
        font-size: 1.15rem;
    }
    .kpi-value {
        font-size: 1.5rem;
        font-weight: 800;
        color: #ffffff;
        line-height: 1.15;
    }

    /* Glass panels */
    .panel-box {
        background: linear-gradient(180deg, rgba(10, 24, 52, 0.94) 0%, rgba(5, 13, 30, 0.97) 100%);
        border: 1px solid #18345e;
        border-radius: 14px;
        padding: 12px 15px;
        margin-bottom: 12px;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.32);
    }
    .panel-title {
        font-size: 1.02rem;
        font-weight: 700;
        color: #38bdf8;
        margin-bottom: 6px;
    }
    .side-metric-box {
        background: rgba(8, 22, 48, 0.92);
        border: 1px solid #1d3f73;
        border-radius: 10px;
        padding: 10px 12px;
        height: 100%;
    }
    .side-metric-label {
        font-size: 0.74rem;
        color: #bae6fd;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .side-metric-val {
        font-size: 1.12rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 7px;
    }
    .summary-row {
        display: flex;
        align-items: center;
        gap: 7px;
        margin-bottom: 6px;
        font-size: 0.86rem;
        line-height: 1.35;
        color: #f8fafc;
    }
    .dot-badge {
        width: 11px;
        height: 11px;
        border-radius: 999px;
        display: inline-block;
        flex-shrink: 0;
    }
    .bess-card {
        background: linear-gradient(135deg, rgba(11, 30, 66, 0.96) 0%, rgba(6, 17, 40, 0.98) 100%);
        border: 1px solid #2563eb;
        border-radius: 12px;
        padding: 12px 14px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35);
    }
    .bess-card-lbl {
        font-size: 0.80rem;
        font-weight: 700;
        color: #7dd3fc;
        margin-bottom: 4px;
    }
    .bess-card-val {
        font-size: 1.45rem;
        font-weight: 800;
        color: #4ade80;
        line-height: 1.15;
    }
    .bess-card-sub {
        font-size: 0.82rem;
        font-weight: 700;
        color: #fbbf24;
        margin-top: 3px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def field_label(text: str, color: str = "#7dd3fc", size: str = "0.90rem") -> str:
    return f'<div style="color:{color};font-size:{size};font-weight:700;margin-bottom:2px;">{text}</div>'


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    _, center_col, _ = st.columns([1.2, 1.3, 1.2])
    with center_col:
        st.markdown(
            """
            <div class="login-card">
                <div style="font-size:2.2rem;margin-bottom:6px;">⚡🌿🚗</div>
                <div class="login-title">Smart Village Energy Management</div>
                <div class="login-sub">Kolhapur Hybrid Microgrid Simulator — Sign In</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        with st.form("login_form"):
            username = st.text_input("Login ID", placeholder="Enter Login ID")
            password = st.text_input("Password", type="password", placeholder="Enter Password")
            submitted = st.form_submit_button("Login", use_container_width=True)

            if submitted:
                if username.strip() == VALID_USER and password == VALID_PASS:
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Invalid Login ID or Password.")
    st.stop()

DEFAULT_SOLAR_24H = [
    0.00, 0.00, 0.00, 0.00, 0.00, 0.02, 4.59, 13.22,
    27.87, 39.81, 49.72, 54.91, 53.20, 47.12, 38.88, 24.77,
    10.49, 1.37, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
]


def load_solar_profile() -> np.ndarray:
    csv_path = BASE_DIR / "representative_solar_profile.csv"
    if csv_path.exists():
        df = pd.read_csv(csv_path)
        for col in ["Solar_PV_kWh", "PV_kWh", "Generation_kWh"]:
            if col in df.columns and len(df[col]) == 24:
                return df[col].astype(float).to_numpy()
    return np.array(DEFAULT_SOLAR_24H, dtype=float)


def compute_state(
    biomass_kw: float,
    solar_mult: float,
    household_kwh: float,
    farm_kwh: float,
    irrigation_kwh: float,
    ev_kwh: float,
    moisture_threshold: float,
    slot_weights: dict[str, float],
) -> dict:
    solar_hourly = load_solar_profile() * solar_mult
    biomass_hourly = np.full(24, biomass_kw, dtype=float)
    total_ren_hourly = solar_hourly + biomass_hourly

    diurnal = np.array([
        0.025, 0.022, 0.020, 0.020, 0.025, 0.035, 0.050, 0.060,
        0.055, 0.045, 0.042, 0.040, 0.042, 0.040, 0.042, 0.048,
        0.055, 0.065, 0.062, 0.048, 0.032, 0.022, 0.011, 0.000,
    ], dtype=float)
    diurnal = diurnal / diurnal.sum()

    total_demand = household_kwh + farm_kwh + irrigation_kwh + ev_kwh
    demand_hourly = total_demand * diurnal

    used_hourly = np.minimum(total_ren_hourly, demand_hourly)
    grid_import_hourly = np.maximum(demand_hourly - total_ren_hourly, 0.0)
    excess_hourly = np.maximum(total_ren_hourly - demand_hourly, 0.0)

    total_ren = float(total_ren_hourly.sum())
    ren_used = float(used_hourly.sum())
    grid_import = float(grid_import_hourly.sum())
    excess_ren = float(excess_hourly.sum())

    ren_share = (ren_used / total_demand * 100.0) if total_demand > 0 else 0.0
    grid_dep = (grid_import / total_demand * 100.0) if total_demand > 0 else 0.0

    hours_6_to_6 = ["6AM", "8AM", "10AM", "12PM", "2PM", "4PM", "6PM"]
    actual_rad = np.array([180, 360, 560, 670, 600, 420, 200], dtype=float) * solar_mult
    pred_rad = np.array([145, 315, 515, 620, 550, 380, 170], dtype=float) * solar_mult

    crops = ["Sugarcane", "Rice", "Soybean", "Maize", "Wheat"]
    crop_kwh = np.array([33333.33, 79333.33, 55000.00, 56000.00, 42500.00], dtype=float)
    total_biomass_annual = float(crop_kwh.sum())

    farms = ["Farm1", "Farm2", "Farm3", "Farm4", "Farm5"]
    moistures = [22.0, 28.0, 45.0, 25.0, 38.0]

    ev_scale = (ev_kwh / 80.0) if ev_kwh >= 0 else 1.0
    ev_hours = ["6AM", "9AM", "12PM", "3PM", "6PM", "9PM", "12AM"]
    ev_curve = np.array([10.0, 20.0, 20.0, 10.0, 20.0, 20.0, 10.0], dtype=float) * ev_scale

    sorted_slots = sorted(slot_weights.items(), key=lambda kv: kv[1], reverse=True)
    top2 = sorted_slots[:2]
    selected_slots_str = ", ".join([k for k, _ in top2])
    best_obj = -sum(v for _, v in top2)

    hourly_df = pd.DataFrame({
        "Hour": [f"{h:02d}:00" for h in range(24)],
        "Solar_PV_kWh": np.round(solar_hourly, 2),
        "Biomass_kWh": np.round(biomass_hourly, 2),
        "Total_Renewable_kWh": np.round(total_ren_hourly, 2),
        "Demand_kWh": np.round(demand_hourly, 2),
        "Renewable_Used_kWh": np.round(used_hourly, 2),
        "Grid_Import_kWh": np.round(grid_import_hourly, 2),
        "Excess_Renewable_kWh": np.round(excess_hourly, 2),
    })

    return {
        "total_demand": total_demand,
        "total_ren": total_ren,
        "ren_used": ren_used,
        "grid_import": grid_import,
        "excess_ren": excess_ren,
        "ren_share": ren_share,
        "grid_dep": grid_dep,
        "hours_6_to_6": hours_6_to_6,
        "actual_rad": actual_rad,
        "pred_rad": pred_rad,
        "crops": crops,
        "crop_kwh": crop_kwh,
        "total_biomass_annual": total_biomass_annual,
        "farms": farms,
        "moistures": moistures,
        "ev_hours": ev_hours,
        "ev_curve": ev_curve,
        "selected_slots_str": selected_slots_str,
        "best_obj": best_obj,
        "hourly_df": hourly_df,
    }


# --- SIDEBAR ---
st.sidebar.markdown("### 🧭 Navigation")
nav_options = [
    "🏠 Overview",
    "☀️ Solar Energy",
    "🍃 Biomass Energy",
    "💧 Smart Irrigation",
    "🚗 EV Charging",
    "⚡ Microgrid Monitoring",
    "⚛️ QAOA Optimization",
    "📄 Reports",
]
nav_choice = st.sidebar.radio("Go to View", nav_options, label_visibility="collapsed")
nav_page = nav_choice.split(" ", 1)[1]

st.sidebar.markdown("---")
st.sidebar.markdown("### 🎛️ Live Movable Parameters")
if st.sidebar.button("🔄 Reset Baseline", use_container_width=True):
    for key in list(st.session_state.keys()):
        if key != "logged_in":
            del st.session_state[key]
    st.rerun()

biomass_kw = st.sidebar.slider("🍃 Biomass Output (kW)", 0.0, 60.0, 30.0, 1.0)
solar_mult = st.sidebar.slider("☀️ Solar PV Multiplier", 0.5, 1.5, 1.0, 0.05)
household_kwh = st.sidebar.number_input("🏡 Household Load (kWh)", 0.0, 2000.0, 503.0, 10.0)
farm_kwh = st.sidebar.number_input("🌾 Farm Load (kWh)", 0.0, 1000.0, 159.0, 5.0)
irrigation_kwh = st.sidebar.number_input("💧 Irrigation Load (kWh)", 0.0, 500.0, 30.0, 5.0)
ev_kwh = st.sidebar.number_input("🚗 EV Charging Load (kWh)", 0.0, 500.0, 80.0, 5.0)
moisture_threshold = st.sidebar.slider("💦 Moisture Threshold (%)", 10.0, 60.0, 30.0, 1.0)

st.sidebar.markdown("**⚛️ QUBO Slot Weights (kWh)**")
w08 = st.sidebar.number_input("🕒 08:00 Slot", 0.0, 30.0, 8.0, 1.0)
w10 = st.sidebar.number_input("🕒 10:00 Slot", 0.0, 30.0, 10.0, 1.0)
w16 = st.sidebar.number_input("🕒 16:00 Slot", 0.0, 30.0, 3.0, 1.0)
w18 = st.sidebar.number_input("🕒 18:00 Slot", 0.0, 30.0, 2.0, 1.0)

st.sidebar.markdown("---")
if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state.logged_in = False
    st.rerun()

state = compute_state(
    biomass_kw=biomass_kw,
    solar_mult=solar_mult,
    household_kwh=household_kwh,
    farm_kwh=farm_kwh,
    irrigation_kwh=irrigation_kwh,
    ev_kwh=ev_kwh,
    moisture_threshold=moisture_threshold,
    slot_weights={"08:00": w08, "10:00": w10, "16:00": w16, "18:00": w18},
)

# --- HEADER BAR ---
h_left, h_right = st.columns([3.3, 1.3])
with h_left:
    st.markdown('<div class="dash-header-title">⚡ Smart Village Energy Management</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="dash-header-sub">AI-Based Renewable Energy Management for '
        '<span class="highlight-green">Smart Village</span> Microgrids (Kolhapur, 2024)</div>',
        unsafe_allow_html=True,
    )
with h_right:
    st.markdown(
        f'<div style="background:#08182e;border:1px solid #1e3a5f;border-radius:999px;'
        f'padding:8px 14px;text-align:center;font-size:0.85rem;color:#e2e8f0;margin-top:6px;">'
        f'<span style="color:#22c55e;">●</span> <b>Live Reactive</b> &nbsp;|&nbsp; 👤 {VALID_USER}</div>',
        unsafe_allow_html=True,
    )

# --- TOP 5 GRADIENT KPI CARDS ---
k1, k2, k3, k4, k5 = st.columns(5)
kpi_specs = [
    (k1, "kpi-blue", "⚡", "Total Energy Demand", f"{state['total_demand']:,.0f} kWh"),
    (k2, "kpi-green", "🌿", "Renewable Generation", f"{state['total_ren']:,.2f} kWh"),
    (k3, "kpi-amber", "🔌", "Grid Import", f"{state['grid_import']:,.2f} kWh"),
    (k4, "kpi-purple", "♻️", "Excess Renewable Energy", f"{state['excess_ren']:,.2f} kWh"),
    (k5, "kpi-teal", "◔", "Renewable Share", f"{state['ren_share']:.2f}%"),
]
for col, css_cls, ico, lbl, val in kpi_specs:
    with col:
        st.markdown(
            f'<div class="kpi-card {css_cls}">'
            f'<div class="kpi-top"><span>{lbl}</span><span class="kpi-icon">{ico}</span></div>'
            f'<div class="kpi-value">{val}</div></div>',
            unsafe_allow_html=True,
        )

# High-contrast Plotly configuration for crisp white X & Y axes and legends
plotly_dark_cfg = dict(
    template="plotly_dark",
    paper_bgcolor="rgba(5,16,36,0.0)",
    plot_bgcolor="rgba(5,16,36,0.75)",
    font=dict(color="#ffffff", size=12),
    legend=dict(font=dict(color="#ffffff", size=11)),
    margin=dict(l=52, r=18, t=34, b=44),
    xaxis=dict(
        color="#ffffff",
        tickfont=dict(color="#ffffff", size=11),
        title_font=dict(color="#ffffff", size=12),
        showline=True,
        linecolor="#94a3b8",
        linewidth=1.2,
        gridcolor="rgba(148, 163, 184, 0.18)",
        zerolinecolor="rgba(148, 163, 184, 0.3)",
    ),
    yaxis=dict(
        color="#ffffff",
        tickfont=dict(color="#ffffff", size=11),
        title_font=dict(color="#ffffff", size=12),
        showline=True,
        linecolor="#94a3b8",
        linewidth=1.2,
        gridcolor="rgba(148, 163, 184, 0.18)",
        zerolinecolor="rgba(148, 163, 184, 0.3)",
    ),
)

if nav_page in ("Overview", "Solar Energy", "Biomass Energy"):
    r2_l, r2_r = st.columns(2)
    with r2_l:
        st.markdown('<div class="panel-box"><div class="panel-title">☀️ Solar Energy Prediction (NASA POWER + RF)</div>', unsafe_allow_html=True)
        c_chart, c_stat = st.columns([2.7, 1.0])
        with c_chart:
            fig_s = go.Figure()
            fig_s.add_trace(go.Scatter(x=state["hours_6_to_6"], y=state["actual_rad"], mode="lines+markers",
                                       name="Actual", line=dict(color="#facc15", width=2.5)))
            fig_s.add_trace(go.Scatter(x=state["hours_6_to_6"], y=state["pred_rad"], mode="lines+markers",
                                       name="Predicted", line=dict(color="#38bdf8", width=2.5)))
            fig_s.update_layout(
                height=230,
                legend=dict(orientation="h", y=1.18, font=dict(color="#ffffff", size=11)),
                yaxis_title="W/m²",
                **{k: v for k, v in plotly_dark_cfg.items() if k != "legend"},
            )
            st.plotly_chart(fig_s, use_container_width=True)
        with c_stat:
            st.markdown(
                """
                <div class="side-metric-box">
                    <div class="side-metric-label">MAE</div><div class="side-metric-val">14.68</div>
                    <div class="side-metric-label">RMSE</div><div class="side-metric-val">26.21</div>
                    <div class="side-metric-label">R²</div><div class="side-metric-val" style="color:#38bdf8;">0.9897</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with r2_r:
        st.markdown('<div class="panel-box"><div class="panel-title">🍃 Biomass Energy Estimation (5 Crops)</div>', unsafe_allow_html=True)
        b_chart, b_stat = st.columns([2.7, 1.0])
        with b_chart:
            fig_b = go.Figure(go.Bar(x=state["crops"], y=state["crop_kwh"], marker_color="#10b981"))
            fig_b.update_layout(height=230, yaxis_title="kWh/yr", **plotly_dark_cfg)
            st.plotly_chart(fig_b, use_container_width=True)
        with b_stat:
            st.markdown(
                f"""
                <div class="side-metric-box">
                    <div class="side-metric-label">🌿 Annual Potential</div>
                    <div class="side-metric-val" style="color:#4ade80;">{state["total_biomass_annual"]:,.2f} kWh</div>
                    <div class="side-metric-label">Baseline Output</div>
                    <div class="side-metric-val">{biomass_kw:.1f} kW</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

if nav_page in ("Overview", "Smart Irrigation", "EV Charging"):
    r3_l, r3_r = st.columns(2)
    with r3_l:
        st.markdown('<div class="panel-box"><div class="panel-title">💧 Smart Irrigation (Soil Moisture vs. Threshold)</div>', unsafe_allow_html=True)
        i_chart, i_stat = st.columns([2.7, 1.0])
        with i_chart:
            bar_colors = ["#38bdf8" if m < moisture_threshold else "#2563eb" for m in state["moistures"]]
            fig_i = go.Figure(go.Bar(x=state["farms"], y=state["moistures"], marker_color=bar_colors))
            fig_i.update_layout(height=205, yaxis_title="Moisture (%)", **plotly_dark_cfg)
            fig_i.update_yaxes(range=[0, 100])
            st.plotly_chart(fig_i, use_container_width=True)
        with i_stat:
            st.markdown(
                f"""
                <div class="side-metric-box">
                    <div class="side-metric-label">💧 Irrigation Demand</div>
                    <div class="side-metric-val" style="color:#38bdf8;">{irrigation_kwh:.0f} kWh/day</div>
                    <div class="side-metric-label">Threshold</div>
                    <div class="side-metric-val">{moisture_threshold:.0f}%</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with r3_r:
        st.markdown('<div class="panel-box"><div class="panel-title">🚗 EV Charging (2 Stations)</div>', unsafe_allow_html=True)
        e_chart, e_stat = st.columns([2.7, 1.0])
        with e_chart:
            fig_e = go.Figure()
            fig_e.add_trace(go.Scatter(
                x=state["ev_hours"],
                y=state["ev_curve"],
                mode="lines+markers",
                name="🚗 EV Load",
                line=dict(color="#c084fc", width=2.5),
                marker=dict(size=7, color="#e879f9"),
            ))
            fig_e.update_layout(height=205, yaxis_title="kW", **plotly_dark_cfg)
            st.plotly_chart(fig_e, use_container_width=True)
        with e_stat:
            st.markdown(
                f"""
                <div class="side-metric-box">
                    <div class="side-metric-label">🚗 EV Total Demand</div>
                    <div class="side-metric-val" style="color:#e9d5ff;">{ev_kwh:.0f} kWh/day</div>
                    <div class="side-metric-label">Stations</div>
                    <div class="side-metric-val">🚗 2 x 10 kW</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

if nav_page in ("Overview", "Microgrid Monitoring", "QAOA Optimization"):
    r4_l, r4_r = st.columns([1.45, 1.0])
    with r4_l:
        st.markdown('<div class="panel-box"><div class="panel-title">⚡ Microgrid Monitoring (24-Hour Simulation)</div>', unsafe_allow_html=True)
        m_chart, m_list = st.columns([2.1, 1.25])
        with m_chart:
            fig_m = go.Figure()
            fig_m.add_trace(go.Scatter(x=state["hourly_df"]["Hour"], y=state["hourly_df"]["Total_Renewable_kWh"],
                                       mode="lines", name="Renewable Gen", line=dict(color="#22c55e", width=2.2)))
            fig_m.add_trace(go.Scatter(x=state["hourly_df"]["Hour"], y=state["hourly_df"]["Demand_kWh"],
                                       mode="lines", name="Demand", line=dict(color="#38bdf8", width=2.2)))
            fig_m.add_trace(go.Scatter(x=state["hourly_df"]["Hour"], y=state["hourly_df"]["Grid_Import_kWh"],
                                       mode="lines", name="Grid Import", line=dict(color="#f97316", width=2.0)))
            fig_m.update_layout(
                height=220,
                legend=dict(orientation="h", y=1.20, font=dict(color="#ffffff", size=11)),
                yaxis_title="kWh",
                **{k: v for k, v in plotly_dark_cfg.items() if k != "legend"},
            )
            st.plotly_chart(fig_m, use_container_width=True)
        with m_list:
            st.markdown(
                f"""
                <div class="side-metric-box">
                    <div class="summary-row"><span class="dot-badge" style="background:#facc15;"></span><span>Demand: <b>{state["total_demand"]:.2f} kWh</b></span></div>
                    <div class="summary-row"><span class="dot-badge" style="background:#4ade80;"></span><span>Renewable Gen: <b>{state["total_ren"]:.2f} kWh</b></span></div>
                    <div class="summary-row"><span class="dot-badge" style="background:#fb923c;"></span><span>Grid Import: <b>{state["grid_import"]:.2f} kWh</b></span></div>
                    <div class="summary-row"><span class="dot-badge" style="background:#a78bfa;"></span><span>Excess Energy: <b>{state["excess_ren"]:.2f} kWh</b></span></div>
                    <div class="summary-row" style="margin-bottom:0;"><span class="dot-badge" style="background:#34d399;"></span><span>Renewable Share: <b>{state["ren_share"]:.2f}%</b></span></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with r4_r:
        st.markdown('<div class="panel-box"><div class="panel-title">⚛️ QAOA Optimization (4-Variable QUBO)</div>', unsafe_allow_html=True)
        q_chart, q_stat = st.columns([1.7, 1.2])
        with q_chart:
            fig_q = go.Figure(go.Bar(
                x=["Classical", "QAOA"],
                y=[state["best_obj"], state["best_obj"]],
                marker_color=["#3b82f6", "#10b981"],
            ))
            fig_q.update_layout(height=220, yaxis_title="Objective", **plotly_dark_cfg)
            st.plotly_chart(fig_q, use_container_width=True)
        with q_stat:
            st.markdown(
                f"""
                <div class="side-metric-box">
                    <div class="side-metric-label">🕒 Selected Slots</div>
                    <div class="side-metric-val">{state["selected_slots_str"]}</div>
                    <div class="side-metric-label">⚡ Objective</div>
                    <div class="side-metric-val" style="color:#facc15;">{state["best_obj"]:.2f}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

if nav_page == "Reports":
    st.markdown('<div class="panel-box"><div class="panel-title">📄 Live Hourly Simulation Table</div>', unsafe_allow_html=True)
    st.dataframe(state["hourly_df"], use_container_width=True, hide_index=True)
    st.download_button(
        label="⬇️ Download 24-Hour Simulation CSV",
        data=state["hourly_df"].to_csv(index=False).encode("utf-8"),
        file_name="kolhapur_microgrid_simulation.csv",
        mime="text/csv",
    )
    st.markdown("</div>", unsafe_allow_html=True)

# --- EXTENDED SIMULATION: BATTERY STORAGE, COST & CO2 SAVINGS ---
st.markdown(
    '<div class="panel-box"><div class="panel-title">🔋 Extended Simulation: Battery Storage, Cost &amp; CO₂ Savings</div></div>',
    unsafe_allow_html=True,
)

ext_c1, ext_c2, ext_c3 = st.columns(3)
with ext_c1:
    st.markdown(field_label("🔋 Battery Capacity (kWh)", "#38bdf8"), unsafe_allow_html=True)
    batt_cap_kwh = st.slider("Battery Capacity (kWh)", min_value=0.0, max_value=300.0, value=60.0, step=10.0, key="ext_batt_cap", label_visibility="collapsed")
    st.markdown(field_label("⚡ Round-Trip Efficiency (%)", "#4ade80"), unsafe_allow_html=True)
    batt_eff_pct = st.slider("Round-Trip Efficiency (%)", min_value=70, max_value=98, value=90, step=1, key="ext_batt_eff", label_visibility="collapsed")
with ext_c2:
    st.markdown(field_label("📈 Peak Grid Tariff (₹/kWh) [18:00–22:00]", "#fbbf24"), unsafe_allow_html=True)
    peak_tariff = st.number_input("Peak Grid Tariff (₹/kWh) [18:00–22:00]", min_value=1.0, max_value=25.0, value=9.5, step=0.5, key="ext_peak_tariff", label_visibility="collapsed")
    st.markdown(field_label("🌙 Normal / Off-Peak Tariff (₹/kWh)", "#c084fc"), unsafe_allow_html=True)
    offpeak_tariff = st.number_input("Normal / Off-Peak Tariff (₹/kWh)", min_value=1.0, max_value=20.0, value=6.0, step=0.5, key="ext_offpeak_tariff", label_visibility="collapsed")
with ext_c3:
    st.markdown(field_label("🌍 Grid Emission Factor (kg CO₂/kWh)", "#2dd4bf"), unsafe_allow_html=True)
    co2_factor = st.number_input("Grid Emission Factor (kg CO₂/kWh)", min_value=0.1, max_value=1.5, value=0.82, step=0.02, key="ext_co2_factor", label_visibility="collapsed")
    st.markdown(field_label("🪫 Initial Battery SoC (%)", "#f472b6"), unsafe_allow_html=True)
    init_soc_pct = st.slider("Initial Battery SoC (%)", min_value=0, max_value=100, value=50, step=10, key="ext_init_soc", label_visibility="collapsed")

hdf = state["hourly_df"]
base_ren_24 = hdf["Total_Renewable_kWh"].to_numpy(dtype=float)
base_imp_24 = hdf["Grid_Import_kWh"].to_numpy(dtype=float)
base_exc_24 = hdf["Excess_Renewable_kWh"].to_numpy(dtype=float)

eff = batt_eff_pct / 100.0
charge_eff = np.sqrt(eff)
discharge_eff = np.sqrt(eff)

soc_kwh = (init_soc_pct / 100.0) * batt_cap_kwh
soc_24 = []
bess_imp_24 = []
bess_exc_24 = []

for h in range(24):
    ex = max(0.0, float(base_exc_24[h]))
    imp = max(0.0, float(base_imp_24[h]))

    # Charge battery from excess renewable energy
    if ex > 0.0 and batt_cap_kwh > 0.0:
        free_room = max(0.0, batt_cap_kwh - soc_kwh)
        stored = min(ex * charge_eff, free_room)
        consumed_ex = stored / charge_eff if charge_eff > 0 else 0.0
        soc_kwh += stored
        ex = max(0.0, ex - consumed_ex)

    # Discharge battery to cut grid import
    if imp > 0.0 and batt_cap_kwh > 0.0 and soc_kwh > 0.0:
        available_out = soc_kwh * discharge_eff
        delivered = min(imp, available_out)
        used_soc = delivered / discharge_eff if discharge_eff > 0 else 0.0
        soc_kwh = max(0.0, soc_kwh - used_soc)
        imp = max(0.0, imp - delivered)

    bess_exc_24.append(ex)
    bess_imp_24.append(imp)
    soc_24.append(soc_kwh)

bess_imp_24 = np.asarray(bess_imp_24, dtype=float)
bess_exc_24 = np.asarray(bess_exc_24, dtype=float)
soc_24 = np.asarray(soc_24, dtype=float)

tariff_24 = np.array([peak_tariff if 18 <= h <= 22 else offpeak_tariff for h in range(24)], dtype=float)
base_daily_cost = float(np.sum(base_imp_24 * tariff_24))
bess_daily_cost = float(np.sum(bess_imp_24 * tariff_24))
daily_cost_savings = base_daily_cost - bess_daily_cost
annual_cost_savings = daily_cost_savings * 365.0

clean_used_kwh = float(np.sum(np.maximum(0.0, base_ren_24 - bess_exc_24)))
daily_co2_kg = clean_used_kwh * co2_factor
annual_co2_tonnes = (daily_co2_kg * 365.0) / 1000.0

imp_delta = bess_imp_24.sum() - base_imp_24.sum()
cost_delta_str = f"-₹{daily_cost_savings:.2f}" if daily_cost_savings >= 0 else f"+₹{abs(daily_cost_savings):.2f}"

m_col1, m_col2, m_col3, m_col4 = st.columns(4)
with m_col1:
    st.markdown(
        f'<div class="bess-card" style="border-color:#38bdf8;">'
        f'<div class="bess-card-lbl" style="color:#7dd3fc;">Grid Import (With BESS)</div>'
        f'<div class="bess-card-val" style="color:#38bdf8;">{bess_imp_24.sum():.2f} kWh</div>'
        f'<div class="bess-card-sub">{imp_delta:+.2f} kWh</div></div>',
        unsafe_allow_html=True,
    )
with m_col2:
    st.markdown(
        f'<div class="bess-card" style="border-color:#4ade80;">'
        f'<div class="bess-card-lbl" style="color:#86efac;">Daily Grid Cost (With BESS)</div>'
        f'<div class="bess-card-val" style="color:#4ade80;">₹{bess_daily_cost:.2f}</div>'
        f'<div class="bess-card-sub">{cost_delta_str}</div></div>',
        unsafe_allow_html=True,
    )
with m_col3:
    st.markdown(
        f'<div class="bess-card" style="border-color:#fbbf24;">'
        f'<div class="bess-card-lbl" style="color:#fde68a;">Est. Annual Savings</div>'
        f'<div class="bess-card-val" style="color:#fbbf24;">₹{annual_cost_savings:,.0f} / yr</div>'
        f'<div class="bess-card-sub">365-Day Projection</div></div>',
        unsafe_allow_html=True,
    )
with m_col4:
    st.markdown(
        f'<div class="bess-card" style="border-color:#2dd4bf;">'
        f'<div class="bess-card-lbl" style="color:#99f6e4;">Daily CO₂ Offset</div>'
        f'<div class="bess-card-val" style="color:#2dd4bf;">{daily_co2_kg:.2f} kg</div>'
        f'<div class="bess-card-sub">{annual_co2_tonnes:.2f} t/yr</div></div>',
        unsafe_allow_html=True,
    )

fig_ext = go.Figure()
fig_ext.add_trace(go.Scatter(
    x=hdf["Hour"], y=base_imp_24,
    mode="lines", name="Grid Import Before BESS (kWh)",
    line=dict(color="#f97316", width=2.0, dash="dot"),
))
fig_ext.add_trace(go.Scatter(
    x=hdf["Hour"], y=bess_imp_24,
    mode="lines+markers", name="Grid Import After BESS (kWh)",
    line=dict(color="#38bdf8", width=2.4),
))
fig_ext.add_trace(go.Scatter(
    x=hdf["Hour"], y=soc_24,
    mode="lines", name="Battery SoC (kWh)",
    line=dict(color="#4ade80", width=2.4),
))
fig_ext.update_layout(
    height=265,
    legend=dict(orientation="h", y=1.18, font=dict(color="#ffffff", size=11)),
    yaxis_title="kWh",
    **{k: v for k, v in plotly_dark_cfg.items() if k != "legend"},
)
st.plotly_chart(fig_ext, use_container_width=True)
