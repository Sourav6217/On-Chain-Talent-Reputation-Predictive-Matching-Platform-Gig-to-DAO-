import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import GLOBAL_CSS

st.set_page_config(page_title="Home · Gig-to-DAO", page_icon="🏠", layout="wide")
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ── Sidebar brand ──
st.sidebar.markdown("""
<div style='padding:12px 8px 20px; text-align:center;'>
  <div style='font-family:Syne,sans-serif;font-size:20px;font-weight:800;
              background:linear-gradient(90deg,#1D9E75,#4de8b4);
              -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
    ⬡ Gig-to-DAO
  </div>
  <div style='font-size:10px;color:#3d5a7a;letter-spacing:0.1em;margin-top:3px;'>TALENT · AI · REPUTATION</div>
</div>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# HERO
# ════════════════════════════════════════════════
st.markdown("""
<div class='hero-section fade-up'>
  <div class='hero-title'>
    Verified Talent.<br>
    <span>AI-Powered Hiring.</span>
  </div>
  <div class='hero-subtitle'>
    We replace inflated CVs with tamper-proof on-chain reputation.
    Our AI predicts job success — not just keyword matches.
    Hire smarter. Get hired faster.
  </div>
  <div style='display:flex;gap:16px;flex-wrap:wrap;align-items:center;'>
    <div class='stat-inline'>🔐 Blockchain-Verified Profiles</div>
    <div class='stat-inline'>🤖 AI Match Scoring</div>
    <div class='stat-inline'>📊 Predictive Analytics</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# METRICS
# ════════════════════════════════════════════════
c1, c2, c3, c4 = st.columns(4)
metrics = [
    ("1,240", "Verified Talents", "▲ +18 this week", "0.1s"),
    ("384",   "Open Jobs",        "▲ +42 this week", "0.2s"),
    ("73%",   "Avg Match Score",  "▲ +4% vs last month", "0.3s"),
    ("512",   "Placements Done",  "▲ +29 this week", "0.4s"),
]
for col, (val, label, delta, delay) in zip([c1,c2,c3,c4], metrics):
    with col:
        st.markdown(f"""
        <div class='metric-card' style='animation-delay:{delay};'>
          <div class='metric-label'>{label}</div>
          <div class='metric-value'>{val}</div>
          <div class='metric-delta'>▲ {delta.replace("▲ ", "")}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# HOW IT WORKS + PROBLEM
# ════════════════════════════════════════════════
col_left, col_right = st.columns([1.1, 1], gap="large")

with col_left:
    st.markdown("""
    <div class='glass-card fade-up delay-2'>
      <div class='section-title'>How it works</div>
      <div class='section-sub'>Three steps from profile to placement</div>

      <div style='display:flex;gap:14px;align-items:flex-start;margin-bottom:20px;'>
        <div class='step-num'>1</div>
        <div>
          <div style='font-weight:600;color:#fff;font-size:14px;margin-bottom:3px;'>Create your verified identity</div>
          <div style='font-size:13px;color:#6b8aaa;line-height:1.6;'>
            Skills, work history, and peer reviews stored immutably.
            Your reputation is <em>yours</em> — not owned by any platform.
          </div>
        </div>
      </div>

      <div style='display:flex;gap:14px;align-items:flex-start;margin-bottom:20px;'>
        <div class='step-num'>2</div>
        <div>
          <div style='font-weight:600;color:#fff;font-size:14px;margin-bottom:3px;'>AI builds your match profile</div>
          <div style='font-size:13px;color:#6b8aaa;line-height:1.6;'>
            Our model scores your fit for any gig — skill match, experience,
            success probability, burnout risk — in real time.
          </div>
        </div>
      </div>

      <div style='display:flex;gap:14px;align-items:flex-start;'>
        <div class='step-num'>3</div>
        <div>
          <div style='font-weight:600;color:#fff;font-size:14px;margin-bottom:3px;'>Companies hire based on data</div>
          <div style='font-size:13px;color:#6b8aaa;line-height:1.6;'>
            Recruiters see ranked candidates with predicted success rates,
            not keyword-stuffed resumes.
          </div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div class='glass-card fade-up delay-3' style='height:100%;'>
      <div class='section-title'>The Problem</div>
      <div class='section-sub'>Why existing platforms fail</div>

      <div style='margin-bottom:16px;'>
        <div style='display:flex;align-items:center;gap:10px;margin-bottom:8px;'>
          <div style='width:8px;height:8px;border-radius:50%;background:#E24B4A;flex-shrink:0;'></div>
          <div style='font-size:14px;color:#c8d8e8;font-weight:500;'>Fake & overstated skills</div>
        </div>
        <div style='font-size:12px;color:#6b8aaa;padding-left:18px;'>LinkedIn has no enforcement. Anyone can claim anything.</div>
      </div>
      <div style='margin-bottom:16px;'>
        <div style='display:flex;align-items:center;gap:10px;margin-bottom:8px;'>
          <div style='width:8px;height:8px;border-radius:50%;background:#E24B4A;flex-shrink:0;'></div>
          <div style='font-size:14px;color:#c8d8e8;font-weight:500;'>No portable reputation</div>
        </div>
        <div style='font-size:12px;color:#6b8aaa;padding-left:18px;'>Switch platforms = start from zero. Your history disappears.</div>
      </div>
      <div style='margin-bottom:16px;'>
        <div style='display:flex;align-items:center;gap:10px;margin-bottom:8px;'>
          <div style='width:8px;height:8px;border-radius:50%;background:#EF9F27;flex-shrink:0;'></div>
          <div style='font-size:14px;color:#c8d8e8;font-weight:500;'>Keyword-only matching</div>
        </div>
        <div style='font-size:12px;color:#6b8aaa;padding-left:18px;'>Algorithms match on buzzwords, not actual performance data.</div>
      </div>
      <div>
        <div style='display:flex;align-items:center;gap:10px;margin-bottom:8px;'>
          <div style='width:8px;height:8px;border-radius:50%;background:#EF9F27;flex-shrink:0;'></div>
          <div style='font-size:14px;color:#c8d8e8;font-weight:500;'>High churn & broken trust</div>
        </div>
        <div style='font-size:12px;color:#6b8aaa;padding-left:18px;'>35% of freelance contracts fail due to skill mismatch.</div>
      </div>

      <hr class='divider'>
      <div style='text-align:center;'>
        <div style='font-size:12px;color:#3d5a7a;margin-bottom:8px;'>Our solution predicts</div>
        <div style='font-family:Syne,sans-serif;font-size:20px;font-weight:800;
                    background:linear-gradient(90deg,#1D9E75,#4de8b4);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
          Future performance, not past resumes
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# INNOVATION ANGLE
# ════════════════════════════════════════════════
st.markdown("""
<div class='glass-card fade-up delay-4' style='text-align:center;padding:36px;'>
  <div style='font-family:Syne,sans-serif;font-size:13px;letter-spacing:0.15em;
              color:#3d5a7a;text-transform:uppercase;margin-bottom:12px;'>Our edge</div>
  <div style='font-family:Syne,sans-serif;font-size:28px;font-weight:800;color:#fff;margin-bottom:20px;'>
    Blockchain Trust · AI Prediction · HR Analytics
  </div>
  <div style='display:flex;justify-content:center;gap:32px;flex-wrap:wrap;'>
    <div style='text-align:center;'>
      <div style='font-size:32px;margin-bottom:6px;'>🔐</div>
      <div style='font-size:13px;color:#4de8b4;font-weight:600;'>Tamper-Proof</div>
      <div style='font-size:12px;color:#6b8aaa;margin-top:3px;'>Soulbound NFT identity</div>
    </div>
    <div style='text-align:center;'>
      <div style='font-size:32px;margin-bottom:6px;'>🤖</div>
      <div style='font-size:13px;color:#7ab8f5;font-weight:600;'>AI Matching</div>
      <div style='font-size:12px;color:#6b8aaa;margin-top:3px;'>Weighted scoring model</div>
    </div>
    <div style='text-align:center;'>
      <div style='font-size:32px;margin-bottom:6px;'>📊</div>
      <div style='font-size:13px;color:#b3aeef;font-weight:600;'>Predictive Analytics</div>
      <div style='font-size:12px;color:#6b8aaa;margin-top:3px;'>Success probability scoring</div>
    </div>
    <div style='text-align:center;'>
      <div style='font-size:32px;margin-bottom:6px;'>⚡</div>
      <div style='font-size:13px;color:#f5c263;font-weight:600;'>Risk Detection</div>
      <div style='font-size:12px;color:#6b8aaa;margin-top:3px;'>Burnout & dropout flags</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
