"""
utils/constants.py
Shared session state keys, editable example profile, and soil symbols.
All initial soil/site values are illustrative, not measured data or calculation constants.
"""
import base64
from pathlib import Path

import streamlit as st


# ── Premium CSS theme ────────────────────────────────────────────────────────
def inject_custom_css():
    """Inject premium CSS with Earth-from-space background and glassmorphism."""
    img_path = Path(__file__).resolve().parent.parent / "img.jpg"
    if img_path.is_file():
        img_b64 = base64.b64encode(img_path.read_bytes()).decode()
        bg_rule = f'url("data:image/jpeg;base64,{img_b64}")'
    else:
        bg_rule = 'linear-gradient(135deg, #0a0e1a 0%, #1a237e 100%)'

    css = f"""
    <style>
    /* ═══════════════════════════════════════════════════════════════════════
       GEOFORGE PREMIUM THEME — Earth-from-Space Dark Mode
       Palette: deep navy #0a0e1a · ocean blue #4fc3f7 · gold #ffd54f
       ═══════════════════════════════════════════════════════════════════════ */

    /* ── Google Font ─────────────────────────────────────────────────────── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap');

    /* ── Background ──────────────────────────────────────────────────────── */
    .stApp {{
        background: {bg_rule};
        background-size: cover;
        background-position: center center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background: linear-gradient(
            180deg,
            rgba(10,14,26,0.82) 0%,
            rgba(10,14,26,0.75) 40%,
            rgba(10,14,26,0.85) 100%
        );
        z-index: 0;
        pointer-events: none;
    }}

    /* ── Global typography ────────────────────────────────────────────────── */
    html, body, .stApp, .stApp * {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }}
    code, pre, .stCodeBlock, [data-testid="stCode"] {{
        font-family: 'JetBrains Mono', 'Fira Code', monospace !important;
    }}

    /* ── Main content area ────────────────────────────────────────────────── */
    .main .block-container {{
        position: relative;
        z-index: 1;
        max-width: 1200px;
        padding-top: 2rem;
    }}

    /* ── Headings ─────────────────────────────────────────────────────────── */
    h1 {{
        background: linear-gradient(135deg, #4fc3f7 0%, #81d4fa 40%, #ffd54f 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800 !important;
        letter-spacing: -0.5px;
        font-size: 2.4rem !important;
        margin-bottom: 0.3rem !important;
    }}
    h2 {{
        color: #b3e5fc !important;
        font-weight: 700 !important;
        letter-spacing: -0.3px;
        border-bottom: 2px solid rgba(79,195,247,0.2);
        padding-bottom: 0.4rem;
    }}
    h3 {{
        color: #81d4fa !important;
        font-weight: 600 !important;
    }}

    /* ── Sidebar ──────────────────────────────────────────────────────────── */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(
            195deg,
            rgba(10,14,26,0.95) 0%,
            rgba(17,24,39,0.98) 100%
        ) !important;
        border-right: 1px solid rgba(79,195,247,0.15);
        backdrop-filter: blur(20px);
    }}
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2 {{
        background: linear-gradient(135deg, #4fc3f7, #ffd54f);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 1.4rem !important;
        border-bottom: none;
    }}
    section[data-testid="stSidebar"] .stMarkdown p {{
        color: #b0bec5 !important;
    }}
    section[data-testid="stSidebar"] hr {{
        border-color: rgba(79,195,247,0.15) !important;
    }}

    /* ── Cards / containers ───────────────────────────────────────────────── */
    [data-testid="stVerticalBlockBorderWrapper"] {{
        background: rgba(17,24,39,0.6) !important;
        border: 1px solid rgba(79,195,247,0.12) !important;
        border-radius: 16px !important;
        backdrop-filter: blur(16px) saturate(1.2);
        -webkit-backdrop-filter: blur(16px) saturate(1.2);
        box-shadow: 0 4px 24px rgba(0,0,0,0.3),
                    inset 0 1px 0 rgba(79,195,247,0.08);
        transition: transform 0.25s cubic-bezier(.4,0,.2,1),
                    box-shadow 0.25s cubic-bezier(.4,0,.2,1),
                    border-color 0.25s ease;
        overflow: hidden;
    }}
    [data-testid="stVerticalBlockBorderWrapper"]:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 32px rgba(79,195,247,0.12),
                    0 4px 24px rgba(0,0,0,0.4);
        border-color: rgba(79,195,247,0.25) !important;
    }}

    /* ── Expanders ────────────────────────────────────────────────────────── */
    details {{
        background: rgba(17,24,39,0.5) !important;
        border: 1px solid rgba(79,195,247,0.1) !important;
        border-radius: 12px !important;
        backdrop-filter: blur(10px);
    }}
    details summary {{
        color: #81d4fa !important;
        font-weight: 600;
    }}
    details summary:hover {{
        color: #ffd54f !important;
    }}

    /* ── Buttons ──────────────────────────────────────────────────────────── */
    .stButton > button {{
        background: linear-gradient(135deg, #0277bd 0%, #0288d1 50%, #039be5 100%) !important;
        color: #ffffff !important;
        border: 1px solid rgba(79,195,247,0.3) !important;
        border-radius: 10px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.3px;
        transition: all 0.3s cubic-bezier(.4,0,.2,1) !important;
        box-shadow: 0 2px 8px rgba(2,119,189,0.3);
    }}
    .stButton > button:hover {{
        background: linear-gradient(135deg, #039be5 0%, #29b6f6 50%, #4fc3f7 100%) !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 16px rgba(79,195,247,0.4) !important;
    }}
    .stButton > button:active {{
        transform: translateY(0px);
    }}

    /* ── Page links ───────────────────────────────────────────────────────── */
    [data-testid="stPageLink"] a {{
        background: rgba(79,195,247,0.08) !important;
        border: 1px solid rgba(79,195,247,0.2) !important;
        border-radius: 10px !important;
        color: #81d4fa !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }}
    [data-testid="stPageLink"] a:hover {{
        background: rgba(79,195,247,0.18) !important;
        border-color: rgba(79,195,247,0.4) !important;
        color: #ffd54f !important;
        transform: translateX(4px);
    }}

    /* ── Inputs ───────────────────────────────────────────────────────────── */
    .stTextInput input, .stNumberInput input, .stSelectbox select,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input {{
        background: rgba(17,24,39,0.7) !important;
        border: 1px solid rgba(79,195,247,0.2) !important;
        border-radius: 8px !important;
        color: #e8eaf6 !important;
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }}
    .stTextInput input:focus, .stNumberInput input:focus {{
        border-color: #4fc3f7 !important;
        box-shadow: 0 0 0 2px rgba(79,195,247,0.15) !important;
    }}
    [data-baseweb="select"] {{
        background: rgba(17,24,39,0.7) !important;
        border-radius: 8px !important;
    }}

    /* ── Data editor / tables ─────────────────────────────────────────────── */
    [data-testid="stDataFrame"],
    .stDataFrame {{
        border-radius: 12px !important;
        overflow: hidden;
        border: 1px solid rgba(79,195,247,0.1) !important;
    }}
    .stDataFrame table {{
        background: rgba(17,24,39,0.6) !important;
    }}
    .stDataFrame th {{
        background: rgba(79,195,247,0.12) !important;
        color: #b3e5fc !important;
        font-weight: 600 !important;
    }}

    /* ── Metrics ──────────────────────────────────────────────────────────── */
    [data-testid="stMetric"] {{
        background: rgba(17,24,39,0.5);
        border: 1px solid rgba(79,195,247,0.1);
        border-radius: 12px;
        padding: 1rem;
        backdrop-filter: blur(10px);
    }}
    [data-testid="stMetricValue"] {{
        color: #4fc3f7 !important;
        font-weight: 700 !important;
    }}
    [data-testid="stMetricLabel"] {{
        color: #90a4ae !important;
        text-transform: uppercase;
        font-size: 0.75rem !important;
        letter-spacing: 0.5px;
    }}

    /* ── Alerts ───────────────────────────────────────────────────────────── */
    .stAlert {{
        border-radius: 12px !important;
        backdrop-filter: blur(10px);
    }}
    [data-testid="stAlert"][data-baseweb="notification"] {{
        border-radius: 12px !important;
    }}

    /* ── Tabs ─────────────────────────────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 4px;
        background: rgba(17,24,39,0.4);
        border-radius: 12px;
        padding: 4px;
    }}
    .stTabs [data-baseweb="tab"] {{
        border-radius: 8px;
        color: #90a4ae !important;
        font-weight: 500;
        transition: all 0.3s ease;
    }}
    .stTabs [aria-selected="true"] {{
        background: rgba(79,195,247,0.15) !important;
        color: #4fc3f7 !important;
        font-weight: 700;
    }}

    /* ── Checkboxes ───────────────────────────────────────────────────────── */
    [data-testid="stCheckbox"] label span {{
        color: #b0bec5 !important;
    }}

    /* ── Captions ─────────────────────────────────────────────────────────── */
    .stCaption, [data-testid="stCaptionContainer"] {{
        color: #78909c !important;
    }}

    /* ── Horizontal rules ─────────────────────────────────────────────────── */
    hr {{
        border: none !important;
        height: 1px !important;
        background: linear-gradient(
            90deg,
            transparent 0%,
            rgba(79,195,247,0.3) 50%,
            transparent 100%
        ) !important;
        margin: 2rem 0 !important;
    }}

    /* ── Plotly charts ────────────────────────────────────────────────────── */
    .js-plotly-plot .plotly {{
        border-radius: 12px;
        overflow: hidden;
    }}

    /* ── Scrollbar ────────────────────────────────────────────────────────── */
    ::-webkit-scrollbar {{
        width: 8px;
        height: 8px;
    }}
    ::-webkit-scrollbar-track {{
        background: rgba(10,14,26,0.4);
    }}
    ::-webkit-scrollbar-thumb {{
        background: rgba(79,195,247,0.25);
        border-radius: 4px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
        background: rgba(79,195,247,0.4);
    }}

    /* ── Fade-in animation ────────────────────────────────────────────────── */
    @keyframes fadeInUp {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to   {{ opacity: 1; transform: translateY(0); }}
    }}
    .main .block-container {{
        animation: fadeInUp 0.6s ease-out;
    }}

    /* ── Selection highlight ──────────────────────────────────────────────── */
    ::selection {{
        background: rgba(79,195,247,0.3);
        color: #ffffff;
    }}

    /* ── Column gaps ──────────────────────────────────────────────────────── */
    [data-testid="stHorizontalBlock"] {{
        gap: 1.2rem !important;
    }}

    /* ── Number input +/- buttons ─────────────────────────────────────────── */
    [data-testid="stNumberInput"] button {{
        background: rgba(79,195,247,0.1) !important;
        border: 1px solid rgba(79,195,247,0.2) !important;
        color: #4fc3f7 !important;
        border-radius: 6px !important;
        transition: all 0.2s ease;
    }}
    [data-testid="stNumberInput"] button:hover {{
        background: rgba(79,195,247,0.2) !important;
    }}

    /* ── Multiselect ──────────────────────────────────────────────────────── */
    [data-baseweb="tag"] {{
        background: rgba(79,195,247,0.15) !important;
        border: 1px solid rgba(79,195,247,0.3) !important;
        border-radius: 6px !important;
        color: #b3e5fc !important;
    }}

    /* ── Download button ──────────────────────────────────────────────────── */
    .stDownloadButton > button {{
        background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 50%, #43a047 100%) !important;
        border: 1px solid rgba(76,175,80,0.3) !important;
        box-shadow: 0 2px 8px rgba(46,125,50,0.3);
    }}
    .stDownloadButton > button:hover {{
        background: linear-gradient(135deg, #2e7d32 0%, #43a047 50%, #66bb6a 100%) !important;
        box-shadow: 0 4px 16px rgba(76,175,80,0.4) !important;
    }}

    /* ── Progress bar ─────────────────────────────────────────────────────── */
    .stProgress > div > div {{
        background: linear-gradient(90deg, #0277bd, #4fc3f7, #ffd54f) !important;
        border-radius: 4px;
    }}

    /* ── Figure / chart containers ─────────────────────────────────────────── */
    [data-testid="stImage"],
    .stPlotlyChart {{
        border-radius: 12px !important;
        overflow: hidden;
        box-shadow: 0 4px 16px rgba(0,0,0,0.3);
    }}

    /* ── Links ─────────────────────────────────────────────────────────────── */
    a {{
        color: #4fc3f7 !important;
        transition: color 0.2s ease;
    }}
    a:hover {{
        color: #ffd54f !important;
    }}

    /* ── Info / Success / Warning / Error boxes ────────────────────────────── */
    [data-testid="stAlert"] {{
        border-radius: 12px !important;
        backdrop-filter: blur(8px);
    }}

    /* ── Tooltips ──────────────────────────────────────────────────────────── */
    [data-testid="stTooltipIcon"] {{
        color: #4fc3f7 !important;
    }}

    /* ── Radio buttons ────────────────────────────────────────────────────── */
    .stRadio label {{
        color: #b0bec5 !important;
        transition: color 0.2s ease;
    }}
    .stRadio label:hover {{
        color: #e8eaf6 !important;
    }}

    /* ── Slider ────────────────────────────────────────────────────────────── */
    .stSlider [data-baseweb="slider"] div[role="slider"] {{
        background: #4fc3f7 !important;
        box-shadow: 0 0 8px rgba(79,195,247,0.4);
    }}

    /* ── Footer area ──────────────────────────────────────────────────────── */
    footer {{
        visibility: hidden;
    }}

    /* ── Custom footer ────────────────────────────────────────────────────── */
    .geo-footer {{
        text-align: center;
        padding: 1.5rem 0;
        color: #546e7a;
        font-size: 0.8rem;
        letter-spacing: 0.5px;
    }}

    /* ── Animated glow on key headings ─────────────────────────────────────── */
    @keyframes subtleGlow {{
        0%, 100% {{ text-shadow: 0 0 8px rgba(79,195,247,0.0); }}
        50%      {{ text-shadow: 0 0 16px rgba(79,195,247,0.15); }}
    }}
    h1 {{
        animation: subtleGlow 4s ease-in-out infinite;
    }}

    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


# IS 1498 soil symbols available in the app
SOIL_SYMBOLS = ["Fill", "SM", "SP", "SW", "SC", "ML", "CL", "CI", "CH", "MH", "GW", "GP", "GM", "GC"]

# Editable starter layer — values are illustrative, not measured soil properties.
DEFAULT_LAYER = {
    "depth_top": 0.0,      # m bgl (below ground level)
    "depth_bot": 1.5,      # m bgl
    "name": "Layer",       # descriptive name
    "symbol": "SM",        # IS 1498 symbol
    "gamma_moist": 18.0,   # kN/m³
    "gamma_sat": 20.0,     # kN/m³
    "c_prime": 0.0,        # kPa  — drained cohesion c'
    "phi_prime": 30.0,     # degrees — drained friction angle φ'
    "cu": 0.0,             # kPa  — undrained shear strength (0 if N/A)
    "is_undrained": False, # True for UU analysis of clay
    "Es_kPa": None,        # Elastic modulus Es in kPa (None if not entered; optional SPT estimate used)
    "N_field": None,       # Observed SPT N (None if not tested)
    "N_corrected": None,   # IS 2131 corrected N (filled by P2)
    "N_refusal": False,    # Refusal is not an exact SPT N
    "N_refusal_note": "", # Reported blows / penetration, if applicable
    # Consolidation params (clay layers only; None if not applicable)
    "Cc": None,            # Compression index
    "Cr": None,            # Recompression index
    "e0": None,            # Initial void ratio
    "Pc_kPa": None,        # Preconsolidation pressure kPa
    "cv_m2s": None,        # Coefficient of consolidation m²/s
    "is_clay": False,      # True if consolidation settlement applies
}


def init_session_state():
    """Initialize all session state keys if not already set."""
    if "layers" not in st.session_state:
        # Synthetic editable example (not the assignment borehole).
        # Retain a nonempty profile for existing modules that expect layers.
        st.session_state.layers = [
            {**DEFAULT_LAYER, "depth_top": 0.0, "depth_bot": 1.5,
             "name": "Example silty sand", "symbol": "SM",
             "gamma_moist": 17.0, "gamma_sat": 19.5,
             "c_prime": 0.0, "phi_prime": 28.0, "N_field": 10},
            {**DEFAULT_LAYER, "depth_top": 1.5, "depth_bot": 5.0,
             "name": "Example medium dense sand", "symbol": "SP",
             "gamma_moist": 19.0, "gamma_sat": 20.5,
             "c_prime": 0.0, "phi_prime": 32.0, "N_field": 25},
            {**DEFAULT_LAYER, "depth_top": 5.0, "depth_bot": 10.0,
             "name": "Example silty clay", "symbol": "CI",
             "gamma_moist": 18.5, "gamma_sat": 18.5,
             "c_prime": 5.0, "phi_prime": 20.0, "cu": 30.0,
             "is_undrained": True, "is_clay": True,
             "Cc": 0.25, "Cr": 0.04, "e0": 0.85, "Pc_kPa": 150.0,
             "cv_m2s": 5.0e-8},
        ]
    if "wt_measured_bgl" not in st.session_state:
        st.session_state.wt_measured_bgl = 3.0   # m bgl, illustrative
    if "wt_design_bgl" not in st.session_state:
        st.session_state.wt_design_bgl = 2.0   # m bgl, illustrative design water level
    if "ground_rl" not in st.session_state:
        st.session_state.ground_rl = 0.0   # m RL, illustrative datum
    if "borehole_name" not in st.session_state:
        st.session_state.borehole_name = "Example profile (edit before design)"
    if "foundation_depth" not in st.session_state:
        st.session_state.foundation_depth = 1.5  # m, editable P1 preview default
