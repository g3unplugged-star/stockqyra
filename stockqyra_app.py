"""
╔═══════════════════════════════════════════════════════╗
║          StockQyra — Indian Stock Intelligence        ║
║          Single-file Streamlit Application            ║
║                                                       ║
║  Run:  streamlit run stockqyra_app.py                 ║
║  Requires: streamlit yfinance pandas plotly numpy     ║
╚═══════════════════════════════════════════════════════╝
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import time
import warnings

warnings.filterwarnings("ignore")

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="StockQyra • Indian Stock Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
* { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }

/* Base */
.stApp { background: #080C18 !important; }
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0C1120 0%,#080C18 100%) !important;
    border-right: 1px solid rgba(0,200,255,0.1) !important;
}

/* Cards */
.q-card {
    background: linear-gradient(135deg,rgba(0,200,255,0.05),rgba(255,255,255,0.02));
    border: 1px solid rgba(0,200,255,0.15);
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 14px;
    backdrop-filter: blur(12px);
}

/* Metric tiles */
.q-metric {
    background: rgba(0,200,255,0.04);
    border: 1px solid rgba(0,200,255,0.12);
    border-radius: 10px;
    padding: 14px;
    text-align: center;
    margin-bottom: 8px;
}
.q-metric-label {
    font-size: 0.68rem;
    color: rgba(180,200,255,0.5);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 4px;
}
.q-metric-value { font-size: 1.35rem; font-weight: 700; color: #E0EAFF; }

/* Veda score display */
.veda-ring {
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1;
}
.veda-label {
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: rgba(0,200,255,0.55);
    margin-bottom: 4px;
}

/* Badges */
.badge-red {
    display: inline-block;
    background: rgba(255,60,60,0.12);
    border: 1px solid rgba(255,60,60,0.35);
    color: #FF7878;
    font-size: 0.7rem;
    font-weight: 500;
    border-radius: 20px;
    padding: 3px 10px;
    margin: 2px 2px 2px 0;
}
.badge-green {
    display: inline-block;
    background: rgba(0,255,130,0.08);
    border: 1px solid rgba(0,255,130,0.25);
    color: #00FF88;
    font-size: 0.7rem;
    border-radius: 20px;
    padding: 3px 10px;
    margin: 2px 2px 2px 0;
}
.badge-festive {
    display: inline-block;
    background: rgba(255,200,0,0.12);
    border: 1px solid rgba(255,200,0,0.35);
    color: #FFD700;
    font-size: 0.7rem;
    font-weight: 600;
    border-radius: 20px;
    padding: 3px 12px;
    margin: 2px 2px 2px 0;
}
.badge-sector {
    display: inline-block;
    background: rgba(140,100,255,0.1);
    border: 1px solid rgba(140,100,255,0.25);
    color: #B89FFF;
    font-size: 0.7rem;
    border-radius: 20px;
    padding: 3px 10px;
    margin: 2px 2px 2px 0;
}

/* Verdict */
.verdict {
    background: linear-gradient(135deg,rgba(0,200,255,0.07),rgba(100,80,255,0.04));
    border-left: 3px solid #00D4FF;
    border-radius: 0 10px 10px 0;
    padding: 12px 16px;
    font-size: 0.85rem;
    font-style: italic;
    color: #C0D8FF;
    margin-top: 10px;
    line-height: 1.6;
}

/* Sub-score bars */
.score-bar-wrap { margin: 5px 0; }
.score-bar-label {
    font-size: 0.68rem;
    color: rgba(200,215,255,0.55);
    margin-bottom: 3px;
    display: flex;
    justify-content: space-between;
}
.score-bar-track {
    height: 5px;
    border-radius: 3px;
    background: rgba(255,255,255,0.06);
    width: 100%;
}
.score-bar-fill {
    height: 5px;
    border-radius: 3px;
}

/* Dividers */
.q-divider {
    height: 1px;
    background: linear-gradient(90deg,transparent,rgba(0,200,255,0.2),transparent);
    margin: 18px 0;
}

/* Logo */
.logo {
    font-size: 1.55rem;
    font-weight: 800;
    background: linear-gradient(135deg,#00D4FF,#9B8FFF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.logo-sub {
    font-size: 0.63rem;
    letter-spacing: 0.2em;
    color: rgba(0,200,255,0.45);
    text-transform: uppercase;
}

/* Ticker */
.ticker-name { font-size: 1.4rem; font-weight: 700; color: #00D4FF; }
.ticker-sub   { font-size: 0.75rem; color: rgba(180,200,255,0.45); margin-top: 2px; }

/* Streamlit widget overrides */
div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.03) !important;
    border-color: rgba(0,200,255,0.18) !important;
    color: #D0E0FF !important;
}
.stTextInput input, .stNumberInput input {
    background: rgba(255,255,255,0.03) !important;
    border-color: rgba(0,200,255,0.18) !important;
    color: #E0EAFF !important;
}
.stButton > button {
    background: linear-gradient(135deg,#0090CC,#0050A0) !important;
    color: white !important;
    border: 1px solid rgba(0,200,255,0.3) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    letter-spacing: 0.03em !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg,#00AAEE,#0066CC) !important;
}
.stDownloadButton > button {
    background: rgba(0,200,255,0.08) !important;
    border: 1px solid rgba(0,200,255,0.25) !important;
    color: #00D4FF !important;
    border-radius: 8px !important;
}

/* Dataframe */
.dataframe thead tr th {
    background: rgba(0,200,255,0.08) !important;
    color: #00D4FF !important;
    font-size: 0.78rem !important;
}
.dataframe tbody tr td {
    color: #C0D0F0 !important;
    font-size: 0.8rem !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #080C18; }
::-webkit-scrollbar-thumb { background: rgba(0,200,255,0.22); border-radius: 10px; }

/* Hide Streamlit chrome */
#MainMenu, footer, header, [data-testid="stDecoration"] { visibility: hidden; }
</style>
""",
    unsafe_allow_html=True,
)

# ─── UNIVERSE ─────────────────────────────────────────────────────────────────
UNIVERSE = {
    "Nifty 50 Core": [
        "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
        "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS",
        "LT.NS", "AXISBANK.NS", "ASIANPAINT.NS", "MARUTI.NS", "TITAN.NS",
        "WIPRO.NS", "NTPC.NS", "BAJFINANCE.NS", "ULTRACEMCO.NS", "M&M.NS",
        "POWERGRID.NS", "SUNPHARMA.NS", "HCLTECH.NS", "TATAMOTORS.NS",
        "DRREDDY.NS", "TECHM.NS", "COALINDIA.NS", "BAJAJFINSV.NS", "DIVISLAB.NS",
        "ADANIPORTS.NS", "ONGC.NS", "HEROMOTOCO.NS", "CIPLA.NS", "BRITANNIA.NS",
        "EICHERMOT.NS", "BPCL.NS", "INDUSINDBK.NS", "GRASIM.NS", "TATACONSUM.NS",
        "HINDALCO.NS", "TATASTEEL.NS", "JSWSTEEL.NS", "APOLLOHOSP.NS",
        "BAJAJ-AUTO.NS", "NESTLEIND.NS", "SHREECEM.NS", "ADANIENT.NS",
        "LTIM.NS", "PIDILITIND.NS", "DMART.NS",
    ],
    "Midcap Gems": [
        "TRENT.NS", "HAVELLS.NS", "GODREJCP.NS", "MARICO.NS", "DABUR.NS",
        "COLPAL.NS", "BERGEPAINT.NS", "MUTHOOTFIN.NS", "SBILIFE.NS", "HDFCLIFE.NS",
        "TORNTPHARM.NS", "LUPIN.NS", "BIOCON.NS", "AMBUJACEM.NS", "SIEMENS.NS",
        "BOSCHLTD.NS", "MOTHERSON.NS", "DLF.NS", "TATAPOWER.NS", "VEDL.NS",
        "ZOMATO.NS", "NAUKRI.NS", "PAGEIND.NS", "JUBLFOOD.NS", "MPHASIS.NS",
    ],
}

ALL_TICKERS = UNIVERSE["Nifty 50 Core"] + UNIVERSE["Midcap Gems"]

FESTIVE_MONTHS = {8, 9, 10, 11}
FESTIVE_SECTORS = {"Consumer Defensive", "Consumer Cyclical"}


# ─── CORE LOGIC ───────────────────────────────────────────────────────────────

@st.cache_data(ttl=3600, show_spinner=False)
def fetch_universe(tickers: tuple) -> pd.DataFrame:
    """
    Fetch fundamental data for a list of NSE tickers via yfinance.
    Returns a DataFrame with normalised fields.

    NOTE on debtToEquity: yfinance reports this as a percentage (e.g. 45.3 means
    a D/E ratio of 0.453). Values >10 are divided by 100; values <=10 are used
    as-is (already a ratio). This heuristic handles yfinance's inconsistency.
    """
    rows = []
    bar = st.progress(0, text="Initialising data fetch…")

    for i, sym in enumerate(tickers):
        try:
            info = yf.Ticker(sym).info

            roe_raw = info.get("returnOnEquity")
            de_raw  = info.get("debtToEquity")
            peg_raw = info.get("pegRatio")

            # Normalise D/E
            if de_raw is not None:
                de_ratio = de_raw / 100.0 if de_raw > 10 else de_raw
            else:
                de_ratio = None

            roe_pct     = (roe_raw * 100) if roe_raw is not None else None
            div_yield   = info.get("dividendYield")
            eps_growth  = info.get("earningsQuarterlyGrowth")

            rows.append(
                {
                    "ticker":     sym.replace(".NS", ""),
                    "name":       info.get("longName") or info.get("shortName") or sym,
                    "sector":     info.get("sector", "Unknown"),
                    "industry":   info.get("industry", ""),
                    "price":      info.get("currentPrice") or info.get("regularMarketPrice"),
                    "pe":         info.get("trailingPE"),
                    "pb":         info.get("priceToBook"),
                    "roe":        roe_pct,
                    "de_ratio":   de_ratio,
                    "peg":        peg_raw,
                    "mcap":       info.get("marketCap"),
                    "high52":     info.get("fiftyTwoWeekHigh"),
                    "low52":      info.get("fiftyTwoWeekLow"),
                    "div_yield":  (div_yield * 100) if div_yield else None,
                    "eps_growth": (eps_growth * 100) if eps_growth else None,
                    "insider_pct": info.get("heldPercentInsiders"),
                    "_raw_de":    de_raw,
                }
            )
        except Exception:
            pass

        bar.progress((i + 1) / len(tickers), text=f"Fetching {sym}…")
        time.sleep(0.08)

    bar.empty()
    return pd.DataFrame(rows)


def compute_veda_score(roe, de_ratio, peg) -> tuple[float, dict]:
    """
    Veda Score  (0 – 100)
    ─────────────────────
    A proprietary quality signal weighted across three axes:
      • ROE quality      — 40 %   (capital efficiency)
      • Balance sheet    — 35 %   (leverage safety)
      • Growth pricing   — 25 %   (PEG: paying for growth)

    IMPORTANT: This is a heuristic screener score, not a backtested alpha signal.
    Validate before using it as an investment thesis.
    """
    s = {}

    # ROE quality (annualised %)
    if roe is None:
        s["roe"] = 28
    elif roe >= 25:  s["roe"] = 100
    elif roe >= 18:  s["roe"] = 82
    elif roe >= 12:  s["roe"] = 62
    elif roe >= 6:   s["roe"] = 40
    elif roe >= 0:   s["roe"] = 20
    else:            s["roe"] = 0

    # Debt / Equity (ratio, lower = safer)
    if de_ratio is None:
        s["de"] = 50
    elif de_ratio < 0.15: s["de"] = 100
    elif de_ratio < 0.40: s["de"] = 87
    elif de_ratio < 0.80: s["de"] = 70
    elif de_ratio < 1.20: s["de"] = 52
    elif de_ratio < 1.80: s["de"] = 33
    elif de_ratio < 2.50: s["de"] = 15
    else:                  s["de"] = 3

    # PEG (< 1 = undervalued vs growth, > 3 = expensive)
    if peg is None or peg <= 0:
        s["peg"] = 42
    elif peg < 0.7:  s["peg"] = 100
    elif peg < 1.0:  s["peg"] = 88
    elif peg < 1.4:  s["peg"] = 72
    elif peg < 2.0:  s["peg"] = 55
    elif peg < 3.0:  s["peg"] = 36
    elif peg < 5.0:  s["peg"] = 18
    else:             s["peg"] = 5

    total = 0.40 * s["roe"] + 0.35 * s["de"] + 0.25 * s["peg"]
    return round(total, 1), s


def detect_red_flags(row: pd.Series) -> list[str]:
    """
    Behavioural & fundamental red-flag detector.

    PRODUCTION NOTE: Promoter pledge data is NOT available via yfinance.
    For pledge screening, integrate:
      - NSE shareholding pattern PDFs (quarterly)
      - Paid APIs: Trendlyne, Tijori Finance, Screener.in API
    The insider_pct fallback below is a rough proxy, not a pledge signal.
    """
    flags = []

    de = row.get("de_ratio")
    roe = row.get("roe")
    pe  = row.get("pe")
    peg = row.get("peg")
    insider = row.get("insider_pct")

    if de is not None and de > 1.5:
        flags.append("⚠ High Leverage  D/E > 1.5")

    if roe is not None and roe < 0:
        flags.append("⚠ Negative ROE  — Capital Destruction")

    if roe is not None and 0 <= roe < 8:
        flags.append("⚠ Weak ROE  < 8%")

    if pe is not None and pe > 90:
        flags.append("⚠ Frothy Valuation  PE > 90×")

    if peg is not None and peg > 3.5:
        flags.append("⚠ Overpriced Growth  PEG > 3.5×")

    if insider is not None and insider < 0.05:
        flags.append("⚠ Very Low Insider Holding  < 5%  (pledge proxy)")

    return flags


def is_festive_pick(sector: str) -> bool:
    """
    Returns True if the stock's sector benefits from India's festive
    demand cycle (August – November: Navratri, Dussehra, Diwali, Dhanteras).

    Backtest note: Validate this against 5-yr sector returns in Aug–Nov
    before making it a marketing claim.
    """
    return (datetime.now().month in FESTIVE_MONTHS) and (sector in FESTIVE_SECTORS)


def generate_verdict(row: pd.Series, score: float, flags: list[str]) -> str:
    """
    Rule-based one-sentence investment verdict.
    Deterministic; no API call required.
    """
    fname = (row.get("name") or row.get("ticker", "This stock")).split()[0]
    de    = row.get("de_ratio")
    roe   = row.get("roe")
    peg   = row.get("peg")
    pe    = row.get("pe")
    n_flags = len(flags)

    # Tier 1 — Elite (≥80, clean)
    if score >= 80 and n_flags == 0:
        if peg and 0 < peg < 1:
            return (
                f"{fname} is a rare compounding machine — high capital efficiency, "
                f"conservative balance sheet, and growth priced below intrinsic value; "
                f"a potential long-term wealth creator for patient capital."
            )
        return (
            f"{fname} exhibits elite fundamental quality with strong returns on equity "
            f"and low leverage — the kind of business profile that outperforms the index "
            f"over complete market cycles."
        )

    # Tier 2 — Good (65–80, ≤1 flag)
    if score >= 65 and n_flags <= 1:
        if roe and roe > 18:
            return (
                f"{fname} delivers above-average capital efficiency with manageable risks "
                f"— suited for growth investors with a 2–3 year horizon, "
                f"though entry price discipline is still warranted."
            )
        return (
            f"{fname} shows solid fundamentals and may reward at the right entry price, "
            f"though it lacks the standout moat characteristics of a top-tier compounder."
        )

    # Tier 3 — Average with concerns (45–65, ≤2 flags)
    if score >= 45 and n_flags <= 2:
        return (
            f"{fname} sits in a mixed middle ground — some positive financial traits "
            f"are offset by balance sheet or valuation concerns; wait for a price "
            f"correction or evidence of debt reduction before committing."
        )

    # Tier 4 — High flags, decent score
    if n_flags >= 2 and score >= 50:
        return (
            f"{fname} has decent earning power but carries structural red flags around "
            f"leverage or governance — treat as speculative only, with strict position "
            f"sizing and stop-loss discipline."
        )

    # Tier 5 — Weak fundamentals
    if score < 40:
        return (
            f"{fname} fails on multiple fundamental counts — weak business economics "
            f"combined with risk flags leave very little margin of safety at any "
            f"reasonable valuation; avoid until a credible turnaround materialises."
        )

    return (
        f"{fname} warrants deeper due diligence before a high-conviction stance; "
        f"the publicly available metrics present a mixed picture that free cash flow "
        f"and management commentary must clarify."
    )


def score_color(s: float) -> str:
    if s >= 72:
        return "#00FF88"
    if s >= 52:
        return "#FFB800"
    return "#FF5555"


def fmt_mcap(v) -> str:
    if v is None:
        return "N/A"
    if v >= 1e12:
        return f"₹{v/1e12:.2f}T"
    if v >= 1e9:
        return f"₹{v/1e9:.0f}B"
    return f"₹{v/1e6:.0f}M"


def fmt_num(v, fmt=".1f", suffix="") -> str:
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "N/A"
    return f"{v:{fmt}}{suffix}"


# ─── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="logo">⚡ StockQyra</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="logo-sub">Indian Stock Intelligence</div>', unsafe_allow_html=True
    )
    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)

    # Universe
    st.markdown(
        '<span style="font-size:0.78rem;font-weight:600;color:rgba(0,200,255,0.7);">'
        "STOCK UNIVERSE</span>",
        unsafe_allow_html=True,
    )
    universe_choice = st.selectbox(
        "Universe",
        ["Nifty 50 Core  (50 stocks)", "Midcap Gems  (25 stocks)", "All  (~75 stocks)"],
        label_visibility="collapsed",
    )
    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)

    # Fundamental filters
    st.markdown(
        '<span style="font-size:0.78rem;font-weight:600;color:rgba(0,200,255,0.7);">'
        "FUNDAMENTAL FILTERS</span>",
        unsafe_allow_html=True,
    )
    min_roe   = st.slider("Min ROE (%)", 0, 50, 10, 1,
                          help="Return on Equity threshold. >15% is generally considered quality.")
    max_de    = st.slider("Max Debt / Equity", 0.0, 3.0, 1.0, 0.1,
                          help="D/E ratio (not %). 0 = no debt; 1.0 = debt equals equity.")
    pe_range  = st.slider("P/E Range", 0, 150, (5, 65), 1)
    min_veda  = st.slider("Min Veda Score", 0, 100, 45, 5,
                          help="Veda Score is a 0–100 proprietary quality signal. "
                               "Weights: ROE 40% | D/E 35% | PEG 25%.")
    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)

    # Sector
    st.markdown(
        '<span style="font-size:0.78rem;font-weight:600;color:rgba(0,200,255,0.7);">'
        "SECTOR</span>",
        unsafe_allow_html=True,
    )
    SECTORS = [
        "All Sectors", "Consumer Defensive", "Consumer Cyclical", "Technology",
        "Financial Services", "Healthcare", "Energy", "Industrials",
        "Basic Materials", "Real Estate", "Communication Services",
    ]
    selected_sector = st.selectbox("Sector", SECTORS, label_visibility="collapsed")
    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)

    # Toggles
    festive_only = st.toggle(
        "🪔  Festive Cycle Only",
        value=False,
        help="Consumer & FMCG stocks during India's Aug–Nov festive season. "
             "Note: validate seasonality with historical data before trading.",
    )
    flags_free = st.toggle("🛡  Red-Flag Free Only", value=False)
    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)

    run_btn = st.button("⚡  Run Screener", use_container_width=True)

    st.markdown(
        """
    <div style="margin-top:20px;font-size:0.62rem;color:rgba(130,150,200,0.38);line-height:1.7;">
    Data via Yahoo Finance (delayed ~15 min).<br>
    Promoter pledge requires NSE/BSE feed — not available here.<br>
    <br>
    ⚠ Not investment advice. Do your own due diligence.
    </div>
    """,
        unsafe_allow_html=True,
    )


# ─── HEADER ───────────────────────────────────────────────────────────────────
hcol1, hcol2 = st.columns([5, 1])
with hcol1:
    st.markdown(
        """
    <div style="padding:6px 0 14px 0;">
        <span style="font-size:2rem;font-weight:800;
            background:linear-gradient(135deg,#00D4FF 0%,#9B8FFF 55%,#C0C0C0 100%);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;">
            StockQyra
        </span>
        <span style="font-size:0.72rem;color:rgba(0,200,255,0.38);
            letter-spacing:0.16em;margin-left:12px;vertical-align:middle;">
            INDIAN STOCK INTELLIGENCE
        </span>
    </div>
    """,
        unsafe_allow_html=True,
    )
with hcol2:
    st.markdown(
        f"""
    <div style="text-align:right;padding:12px 0;font-size:0.72rem;color:rgba(130,150,200,0.4);">
        {datetime.now().strftime("%d %b %Y")}<br>
        <span style="color:rgba(0,200,255,0.4);">{datetime.now().strftime("%H:%M")} IST</span>
    </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)


# ─── SESSION STATE ────────────────────────────────────────────────────────────
for key in ("raw_df", "display_df"):
    if key not in st.session_state:
        st.session_state[key] = None


# ─── LANDING STATE ────────────────────────────────────────────────────────────
if not run_btn and st.session_state.raw_df is None:
    st.markdown(
        """
    <div style="text-align:center;padding:50px 0 30px 0;">
        <div style="font-size:2.5rem;margin-bottom:14px;">⚡</div>
        <div style="font-size:1.45rem;font-weight:700;color:#00D4FF;margin-bottom:10px;">
            Screen Smarter. Invest with Conviction.
        </div>
        <div style="font-size:0.86rem;color:rgba(170,190,240,0.5);
            max-width:500px;margin:0 auto;line-height:1.75;">
            Configure filters in the sidebar and hit <strong style="color:#00D4FF;">Run Screener</strong>
            to rank Indian stocks by the <em>Veda Score</em> — a quality signal built on
            ROE, Debt/Equity and PEG.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    fc1, fc2, fc3 = st.columns(3)
    feature_cards = [
        (
            "🔮", "Veda Score", "#00D4FF",
            "Proprietary 0–100 quality score weighing ROE (40%), "
            "balance-sheet safety (35%), and growth pricing via PEG (25%).",
        ),
        (
            "🚩", "Red Flag Radar", "#FF7878",
            "Alerts for high leverage, capital destruction (negative ROE), "
            "frothy valuations, and low insider holding as a pledge proxy.",
        ),
        (
            "🪔", "Festive Cycle Scanner", "#FFD700",
            "Flags Consumer & FMCG plays during India's Aug–Nov festive "
            "demand window — Navratri through Diwali.",
        ),
    ]
    for col, (icon, title, color, desc) in zip([fc1, fc2, fc3], feature_cards):
        with col:
            st.markdown(
                f"""
            <div class="q-card">
                <div style="font-size:1.4rem;margin-bottom:8px;">{icon}</div>
                <div style="font-weight:700;color:{color};margin-bottom:6px;font-size:0.95rem;">
                    {title}
                </div>
                <div style="font-size:0.78rem;color:rgba(170,190,240,0.5);line-height:1.65;">
                    {desc}
                </div>
            </div>
            """,
                unsafe_allow_html=True,
            )


# ─── RUN SCREENER ─────────────────────────────────────────────────────────────
if run_btn:
    if "50 stocks" in universe_choice:
        tickers = UNIVERSE["Nifty 50 Core"]
    elif "25 stocks" in universe_choice:
        tickers = UNIVERSE["Midcap Gems"]
    else:
        tickers = ALL_TICKERS

    with st.spinner(""):
        df = fetch_universe(tuple(tickers))

    if df.empty:
        st.error("No data returned. Check network connection or try again.")
        st.stop()

    # Compute scores, flags, and verdicts
    vs_list, sub_list, flag_list, festive_list, verdict_list = [], [], [], [], []
    for _, row in df.iterrows():
        vs, subs = compute_veda_score(row.get("roe"), row.get("de_ratio"), row.get("peg"))
        flags   = detect_red_flags(row)
        festive = is_festive_pick(row.get("sector", ""))
        verdict = generate_verdict(row, vs, flags)
        vs_list.append(vs)
        sub_list.append(subs)
        flag_list.append(flags)
        festive_list.append(festive)
        verdict_list.append(verdict)

    df["veda_score"]  = vs_list
    df["sub_scores"]  = sub_list
    df["flags"]       = flag_list
    df["is_festive"]  = festive_list
    df["verdict"]     = verdict_list

    st.session_state.raw_df = df


# ─── RESULTS ──────────────────────────────────────────────────────────────────
if st.session_state.raw_df is not None:
    df = st.session_state.raw_df.copy()

    # Apply sidebar filters
    mask = pd.Series([True] * len(df))
    if df["roe"].notna().any():
        mask &= df["roe"].isna() | (df["roe"] >= min_roe)
    if df["de_ratio"].notna().any():
        mask &= df["de_ratio"].isna() | (df["de_ratio"] <= max_de)
    if df["pe"].notna().any():
        mask &= df["pe"].isna() | ((df["pe"] >= pe_range[0]) & (df["pe"] <= pe_range[1]))
    mask &= df["veda_score"] >= min_veda
    if selected_sector != "All Sectors":
        mask &= df["sector"] == selected_sector
    if festive_only:
        mask &= df["is_festive"]
    if flags_free:
        mask &= df["flags"].apply(len) == 0

    df = df[mask].sort_values("veda_score", ascending=False).reset_index(drop=True)

    # Summary metrics row
    sm1, sm2, sm3, sm4 = st.columns(4)
    avg_vs = df["veda_score"].mean() if not df.empty else 0
    flagged_n = df["flags"].apply(lambda x: len(x) > 0).sum() if not df.empty else 0
    festive_n = int(df["is_festive"].sum()) if not df.empty else 0

    for col, label, val, color in [
        (sm1, "Stocks Found",  str(len(df)),    "#00D4FF"),
        (sm2, "Avg Veda Score", f"{avg_vs:.1f}", score_color(avg_vs)),
        (sm3, "Red Flagged",   str(flagged_n),   "#FF7878"),
        (sm4, "Festive Picks", ("🪔 " if festive_n else "") + str(festive_n), "#FFD700"),
    ]:
        with col:
            st.markdown(
                f"""<div class="q-metric">
                    <div class="q-metric-label">{label}</div>
                    <div class="q-metric-value" style="color:{color};">{val}</div>
                </div>""",
                unsafe_allow_html=True,
            )

    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)

    if df.empty:
        st.warning("No stocks pass the current filters. Try relaxing your criteria.")
        st.stop()

    # ── Stock cards ──────────────────────────────────────────────────────────
    st.markdown(
        f'<div style="font-size:1.1rem;font-weight:700;color:#E0EAFF;margin-bottom:14px;">'
        f"Results — {len(df)} Stock{'s' if len(df) != 1 else ''} Ranked by Veda Score"
        f"</div>",
        unsafe_allow_html=True,
    )

    for rank, (_, row) in enumerate(df.iterrows(), 1):
        vs     = row["veda_score"]
        subs   = row["sub_scores"]
        flags  = row["flags"]
        sc     = score_color(vs)
        prefix = "🪔 " if row["is_festive"] else ""
        label  = (
            f"{prefix}#{rank}  {row['ticker']}  ·  {row['name']}  "
            f"|  Veda {vs}  {'⚠' if flags else '✓'}"
        )

        with st.expander(label, expanded=(rank == 1)):
            c_left, c_mid, c_right = st.columns([2.2, 2, 1.5])

            # LEFT — fundamentals grid
            with c_left:
                st.markdown(
                    f"""
                <div class="ticker-name">{row['ticker']}</div>
                <div class="ticker-sub">{row['name']}</div>
                <div style="margin:10px 0 12px 0;">
                    <span class="badge-sector">{row['sector']}</span>
                    {'<span class="badge-festive">🪔 Festive Sector</span>' if row['is_festive'] else ''}
                </div>
                """,
                    unsafe_allow_html=True,
                )

                pairs = [
                    ("Price",       f"₹{row['price']:,.1f}"   if row['price']     else "N/A"),
                    ("Market Cap",  fmt_mcap(row['mcap'])),
                    ("P/E",         fmt_num(row['pe'],  ".1f", "×")),
                    ("P/B",         fmt_num(row['pb'],  ".2f", "×")),
                    ("ROE",         fmt_num(row['roe'], ".1f", "%")),
                    ("Debt / Eq",   fmt_num(row['de_ratio'], ".2f")),
                    ("PEG",         fmt_num(row['peg'], ".2f", "×")),
                    ("Div Yield",   fmt_num(row['div_yield'], ".2f", "%")),
                ]
                g1, g2 = st.columns(2)
                for i, (lbl, val) in enumerate(pairs):
                    target = g1 if i % 2 == 0 else g2
                    target.markdown(
                        f"""<div class="q-metric">
                            <div class="q-metric-label">{lbl}</div>
                            <div class="q-metric-value" style="font-size:0.95rem;">{val}</div>
                        </div>""",
                        unsafe_allow_html=True,
                    )

            # MIDDLE — Veda Score, sub-scores, flags, verdict
            with c_mid:
                st.markdown(
                    f"""
                <div style="text-align:center;padding:6px 0 16px 0;">
                    <div class="veda-label">Veda Score</div>
                    <div class="veda-ring" style="color:{sc};">{vs}</div>
                    <div style="font-size:0.65rem;color:rgba(130,150,200,0.35);margin-top:4px;">
                        out of 100
                    </div>
                </div>
                """,
                    unsafe_allow_html=True,
                )

                bars = [
                    ("ROE Quality",  subs.get("roe", 0), "#00D4FF"),
                    ("Debt Safety",  subs.get("de", 0),  "#9B8FFF"),
                    ("PEG Pricing",  subs.get("peg", 0), "#FFB800"),
                ]
                for blabel, bval, bcolor in bars:
                    st.markdown(
                        f"""
                    <div class="score-bar-wrap">
                        <div class="score-bar-label">
                            <span>{blabel}</span><span>{bval}/100</span>
                        </div>
                        <div class="score-bar-track">
                            <div class="score-bar-fill" style="width:{bval}%;background:{bcolor};"></div>
                        </div>
                    </div>""",
                        unsafe_allow_html=True,
                    )

                st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

                if flags:
                    for f in flags:
                        st.markdown(
                            f'<span class="badge-red">{f}</span>', unsafe_allow_html=True
                        )
                else:
                    st.markdown(
                        '<span class="badge-green">✓ No Red Flags Detected</span>',
                        unsafe_allow_html=True,
                    )

                st.markdown(
                    f'<div class="verdict">{row["verdict"]}</div>', unsafe_allow_html=True
                )

            # RIGHT — 52-week position gauge
            with c_right:
                price  = row.get("price")
                h52    = row.get("high52")
                l52    = row.get("low52")

                if price and h52 and l52 and h52 > l52:
                    pos_pct = round((price - l52) / (h52 - l52) * 100, 1)

                    fig = go.Figure(
                        go.Indicator(
                            mode="gauge+number",
                            value=pos_pct,
                            number={"suffix": "%", "font": {"size": 18, "color": "#00D4FF"}},
                            title={"text": "52-Week Position", "font": {"size": 10, "color": "#506070"}},
                            gauge={
                                "axis": {
                                    "range": [0, 100],
                                    "tickcolor": "#304060",
                                    "tickfont": {"size": 8, "color": "#405060"},
                                },
                                "bar": {"color": sc, "thickness": 0.22},
                                "bgcolor": "rgba(0,0,0,0)",
                                "bordercolor": "rgba(0,200,255,0.15)",
                                "steps": [
                                    {"range": [0, 33],   "color": "rgba(255,60,60,0.08)"},
                                    {"range": [33, 66],  "color": "rgba(255,180,0,0.08)"},
                                    {"range": [66, 100], "color": "rgba(0,255,130,0.08)"},
                                ],
                            },
                        )
                    )
                    fig.update_layout(
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        height=170,
                        margin=dict(l=8, r=8, t=28, b=8),
                        font=dict(color="#506070"),
                    )
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                    st.markdown(
                        f"""
                    <div style="text-align:center;font-size:0.68rem;color:rgba(130,150,200,0.45);">
                        ↓ ₹{l52:,.0f} &nbsp;&nbsp; ↑ ₹{h52:,.0f}
                    </div>""",
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        '<div style="color:rgba(130,150,200,0.3);font-size:0.75rem;'
                        'text-align:center;padding-top:40px;">52W data unavailable</div>',
                        unsafe_allow_html=True,
                    )

    # ── Summary table ─────────────────────────────────────────────────────────
    st.markdown('<div class="q-divider"></div>', unsafe_allow_html=True)
    st.markdown(
        '<div style="font-size:1.05rem;font-weight:700;color:#E0EAFF;margin-bottom:10px;">'
        "Quick Comparison Table</div>",
        unsafe_allow_html=True,
    )

    tbl = df[["ticker", "name", "sector", "price", "pe", "roe", "de_ratio", "peg", "veda_score"]].copy()
    tbl.columns = ["Ticker", "Company", "Sector", "Price ₹", "P/E ×", "ROE %", "D/E", "PEG ×", "Veda Score"]
    tbl = tbl.round(2)

    st.dataframe(
        tbl.style.background_gradient(subset=["Veda Score"], cmap="Blues")
               .format(
                   {
                       "Price ₹": lambda v: f"₹{v:,.1f}" if pd.notna(v) else "N/A",
                       "ROE %":   lambda v: f"{v:.1f}%"   if pd.notna(v) else "N/A",
                       "Veda Score": "{:.1f}",
                   }
               ),
        use_container_width=True,
        height=min(320, 60 + 35 * len(tbl)),
    )

    # CSV export
    csv_data = tbl.to_csv(index=False)
    st.download_button(
        label="⬇  Export CSV",
        data=csv_data,
        file_name=f"stockqyra_screen_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
        mime="text/csv",
    )

    st.markdown(
        """
    <div style="margin-top:28px;padding:14px 18px;
        background:rgba(255,180,0,0.05);border:1px solid rgba(255,180,0,0.15);
        border-radius:10px;font-size:0.72rem;color:rgba(200,180,100,0.6);line-height:1.7;">
        <strong style="color:rgba(255,200,80,0.7);">Disclaimer:</strong>
        StockQyra is a research and screening tool only.
        Data is sourced from Yahoo Finance and may be delayed or inaccurate.
        Veda Score is a heuristic — not a backtested alpha signal.
        Promoter pledge detection requires live NSE/BSE filings integration.
        Nothing on this platform constitutes investment advice.
        Always verify data independently before making any financial decision.
    </div>
    """,
        unsafe_allow_html=True,
    )
