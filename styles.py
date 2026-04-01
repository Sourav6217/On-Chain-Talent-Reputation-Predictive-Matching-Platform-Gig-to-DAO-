GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 1100px !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a1628 0%, #0d1f3c 100%) !important;
    border-right: 1px solid rgba(29,158,117,0.2) !important;
}
[data-testid="stSidebar"] * {
    color: #c8d8e8 !important;
}
[data-testid="stSidebarNav"] a {
    border-radius: 10px !important;
    transition: all 0.2s ease !important;
}
[data-testid="stSidebarNav"] a:hover {
    background: rgba(29,158,117,0.15) !important;
    padding-left: 1.2rem !important;
}
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: rgba(29,158,117,0.25) !important;
    border-left: 3px solid #1D9E75 !important;
}

/* ── Animations ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(22px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}
@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(29,158,117,0.35); }
    50%       { box-shadow: 0 0 0 12px rgba(29,158,117,0); }
}
@keyframes shimmer {
    0%   { background-position: -700px 0; }
    100% { background-position: 700px 0; }
}
@keyframes fillBar {
    from { width: 0%; }
    to   { width: var(--target-w); }
}
@keyframes countUp {
    from { opacity: 0; transform: scale(0.8); }
    to   { opacity: 1; transform: scale(1); }
}

.fade-up   { animation: fadeUp  0.55s ease both; }
.fade-in   { animation: fadeIn  0.4s  ease both; }
.delay-1   { animation-delay: 0.1s; }
.delay-2   { animation-delay: 0.2s; }
.delay-3   { animation-delay: 0.3s; }
.delay-4   { animation-delay: 0.4s; }
.delay-5   { animation-delay: 0.5s; }

/* ── Metric Cards ── */
.metric-card {
    background: linear-gradient(135deg, #0d1f3c 0%, #0a2d20 100%);
    border: 1px solid rgba(29,158,117,0.3);
    border-radius: 16px;
    padding: 20px 22px;
    animation: fadeUp 0.5s ease both;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    position: relative;
    overflow: hidden;
}
.metric-card::before {
    content: '';
    position: absolute;
    top: -30px; right: -30px;
    width: 90px; height: 90px;
    border-radius: 50%;
    background: rgba(29,158,117,0.08);
}
.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 32px rgba(29,158,117,0.18);
}
.metric-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #6b8aaa;
    margin-bottom: 8px;
    font-family: 'DM Sans', sans-serif;
}
.metric-value {
    font-size: 30px;
    font-weight: 700;
    font-family: 'Syne', sans-serif;
    color: #ffffff;
    line-height: 1;
    animation: countUp 0.6s ease both;
}
.metric-delta {
    font-size: 12px;
    color: #1D9E75;
    margin-top: 6px;
    display: flex;
    align-items: center;
    gap: 4px;
}

/* ── Hero ── */
.hero-section {
    background: linear-gradient(135deg, #061322 0%, #0a2d20 50%, #061322 100%);
    border: 1px solid rgba(29,158,117,0.25);
    border-radius: 24px;
    padding: 48px 48px;
    position: relative;
    overflow: hidden;
    animation: fadeUp 0.5s ease both;
}
.hero-section::before {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 320px; height: 320px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(29,158,117,0.12) 0%, transparent 70%);
}
.hero-section::after {
    content: '';
    position: absolute;
    bottom: -60px; left: 60px;
    width: 200px; height: 200px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(29,100,200,0.08) 0%, transparent 70%);
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 44px;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.15;
    margin-bottom: 16px;
}
.hero-title span {
    background: linear-gradient(90deg, #1D9E75, #4de8b4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-subtitle {
    font-size: 17px;
    color: #8ba8c4;
    line-height: 1.7;
    max-width: 520px;
    margin-bottom: 32px;
}

/* ── Buttons ── */
.btn-primary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: linear-gradient(135deg, #1D9E75, #159060);
    color: #fff !important;
    padding: 12px 28px;
    border-radius: 50px;
    font-weight: 600;
    font-size: 14px;
    text-decoration: none;
    border: none;
    cursor: pointer;
    transition: all 0.25s;
    animation: pulse 2.5s infinite;
    font-family: 'DM Sans', sans-serif;
}
.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(29,158,117,0.45);
}
.btn-outline {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: transparent;
    color: #c8d8e8 !important;
    padding: 12px 24px;
    border-radius: 50px;
    font-weight: 500;
    font-size: 14px;
    border: 1px solid rgba(200,216,232,0.25);
    cursor: pointer;
    transition: all 0.25s;
    font-family: 'DM Sans', sans-serif;
}
.btn-outline:hover {
    border-color: #1D9E75;
    color: #1D9E75 !important;
    background: rgba(29,158,117,0.07);
}

/* ── Glass Cards ── */
.glass-card {
    background: rgba(13,31,60,0.7);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(29,158,117,0.2);
    border-radius: 20px;
    padding: 24px;
    animation: fadeUp 0.5s ease both;
    transition: all 0.3s ease;
}
.glass-card:hover {
    border-color: rgba(29,158,117,0.45);
    box-shadow: 0 8px 32px rgba(29,158,117,0.12);
    transform: translateY(-3px);
}

/* ── Section headings ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 4px;
}
.section-sub {
    font-size: 13px;
    color: #6b8aaa;
    margin-bottom: 24px;
}

/* ── Tags / Badges ── */
.tag {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 50px;
    font-size: 11px;
    font-weight: 600;
    margin: 3px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.tag-green  { background: rgba(29,158,117,0.18); color: #4de8b4; border: 1px solid rgba(29,158,117,0.3); }
.tag-blue   { background: rgba(56,138,221,0.15); color: #7ab8f5; border: 1px solid rgba(56,138,221,0.3); }
.tag-amber  { background: rgba(239,159,39,0.15); color: #f5c263; border: 1px solid rgba(239,159,39,0.3); }
.tag-purple { background: rgba(127,119,221,0.15); color: #b3aeef; border: 1px solid rgba(127,119,221,0.3); }
.tag-red    { background: rgba(226,75,74,0.15); color: #f08080; border: 1px solid rgba(226,75,74,0.3); }

/* ── Progress bars ── */
.bar-track {
    background: rgba(255,255,255,0.07);
    border-radius: 6px;
    height: 8px;
    overflow: hidden;
    margin: 6px 0 14px;
}
.bar-fill {
    height: 8px;
    border-radius: 6px;
    background: linear-gradient(90deg, #1D9E75, #4de8b4);
    animation: fillBar 1s ease both;
    animation-delay: 0.3s;
}
.bar-fill-amber {
    background: linear-gradient(90deg, #EF9F27, #f5c263);
}
.bar-fill-blue {
    background: linear-gradient(90deg, #378ADD, #7ab8f5);
}

/* ── NFT Card ── */
.nft-card {
    background: linear-gradient(135deg, #0a2d20, #0d1f3c);
    border: 1px solid #1D9E75;
    border-radius: 18px;
    padding: 20px;
    position: relative;
    overflow: hidden;
}
.nft-card::before {
    content: '◆';
    position: absolute;
    right: -10px; top: -10px;
    font-size: 80px;
    color: rgba(29,158,117,0.06);
}
.nft-hex {
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    color: #1D9E75;
    letter-spacing: 0.05em;
}

/* ── Job rows ── */
.job-card {
    background: rgba(13,31,60,0.5);
    border: 1px solid rgba(29,158,117,0.15);
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 16px;
    transition: all 0.25s ease;
    animation: fadeUp 0.5s ease both;
}
.job-card:hover {
    border-color: rgba(29,158,117,0.45);
    background: rgba(13,31,60,0.85);
    transform: translateX(4px);
}
.job-avatar {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 14px;
    flex-shrink: 0;
    font-family: 'Syne', sans-serif;
}

/* ── Score pill ── */
.score-pill {
    padding: 6px 14px;
    border-radius: 50px;
    font-size: 13px;
    font-weight: 700;
    white-space: nowrap;
    font-family: 'Syne', sans-serif;
}
.score-high   { background: rgba(29,158,117,0.2); color: #4de8b4; border: 1px solid rgba(29,158,117,0.4); }
.score-medium { background: rgba(239,159,39,0.2); color: #f5c263; border: 1px solid rgba(239,159,39,0.4); }
.score-low    { background: rgba(226,75,74,0.15); color: #f08080; border: 1px solid rgba(226,75,74,0.3); }

/* ── Risk badge ── */
.risk-low  { background: rgba(29,158,117,0.15); color: #4de8b4; border: 1px solid rgba(29,158,117,0.3); padding: 5px 14px; border-radius: 50px; font-size: 12px; font-weight: 600; }
.risk-med  { background: rgba(239,159,39,0.15); color: #f5c263; border: 1px solid rgba(239,159,39,0.3); padding: 5px 14px; border-radius: 50px; font-size: 12px; font-weight: 600; }
.risk-high { background: rgba(226,75,74,0.15); color: #f08080; border: 1px solid rgba(226,75,74,0.3); padding: 5px 14px; border-radius: 50px; font-size: 12px; font-weight: 600; }

/* ── Divider ── */
.divider { border: none; border-top: 1px solid rgba(29,158,117,0.15); margin: 18px 0; }

/* ── Steps ── */
.step-num {
    width: 32px; height: 32px;
    border-radius: 50%;
    background: rgba(29,158,117,0.2);
    border: 1px solid rgba(29,158,117,0.5);
    display: flex; align-items: center; justify-content: center;
    font-weight: 700; font-size: 13px;
    color: #4de8b4;
    flex-shrink: 0;
    font-family: 'Syne', sans-serif;
}

/* ── Streamlit button override ── */
.stButton > button {
    background: linear-gradient(135deg, #1D9E75, #159060) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 10px 28px !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all 0.25s ease !important;
    letter-spacing: 0.02em;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 20px rgba(29,158,117,0.4) !important;
}

/* ── Select & Input ── */
.stSelectbox [data-baseweb="select"] > div,
.stTextInput > div > div > input {
    background: rgba(13,31,60,0.8) !important;
    border: 1px solid rgba(29,158,117,0.25) !important;
    border-radius: 10px !important;
    color: #c8d8e8 !important;
}

/* ── Avatar circle ── */
.avatar {
    width: 52px; height: 52px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-weight: 700; font-size: 16px;
    font-family: 'Syne', sans-serif;
    flex-shrink: 0;
}
.avatar-green  { background: rgba(29,158,117,0.2); color: #4de8b4; border: 2px solid rgba(29,158,117,0.4); }
.avatar-blue   { background: rgba(56,138,221,0.2); color: #7ab8f5; border: 2px solid rgba(56,138,221,0.4); }
.avatar-amber  { background: rgba(239,159,39,0.2); color: #f5c263; border: 2px solid rgba(239,159,39,0.4); }
.avatar-purple { background: rgba(127,119,221,0.2); color: #b3aeef; border: 2px solid rgba(127,119,221,0.4); }

/* ── Candidate row ── */
.cand-row {
    display: flex; align-items: center; gap: 14px;
    padding: 12px 0;
    border-bottom: 1px solid rgba(29,158,117,0.1);
}
.cand-row:last-child { border-bottom: none; }

/* ── Formula box ── */
.formula-box {
    background: rgba(6,19,34,0.8);
    border: 1px solid rgba(29,158,117,0.2);
    border-left: 3px solid #1D9E75;
    border-radius: 8px;
    padding: 14px 16px;
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    color: #6b8aaa;
    line-height: 1.9;
}
.formula-box .hl { color: #4de8b4; font-weight: 600; }

/* ── Stat badge ── */
.stat-inline {
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(29,158,117,0.1);
    border: 1px solid rgba(29,158,117,0.2);
    padding: 4px 12px; border-radius: 50px;
    font-size: 12px; color: #4de8b4; font-weight: 500;
}

/* ── Stmetric overrides ── */
[data-testid="stMetric"] {
    background: rgba(13,31,60,0.6) !important;
    border: 1px solid rgba(29,158,117,0.2) !important;
    border-radius: 14px !important;
    padding: 16px !important;
}
[data-testid="stMetricValue"] { color: #ffffff !important; font-family: 'Syne', sans-serif !important; }
[data-testid="stMetricDelta"] { color: #1D9E75 !important; }
[data-testid="stMetricLabel"] { color: #6b8aaa !important; }

/* ── Page background ── */
.stApp {
    background: #040d1a !important;
}
</style>
"""
