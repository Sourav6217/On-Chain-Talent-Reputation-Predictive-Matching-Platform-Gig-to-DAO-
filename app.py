import streamlit as st

st.set_page_config(
    page_title="Gig-to-DAO · Talent Platform",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded",
)

from styles import GLOBAL_CSS
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ── Sidebar brand ──
st.sidebar.markdown("""
<div style='padding: 12px 8px 24px; text-align: center;'>
  <div style='font-family: Syne, sans-serif; font-size: 22px; font-weight: 800;
              background: linear-gradient(90deg, #1D9E75, #4de8b4);
              -webkit-background-clip: text; -webkit-text-fill-color: transparent;
              letter-spacing: -0.5px;'>
    ⬡ Gig-to-DAO
  </div>
  <div style='font-size: 11px; color: #3d5a7a; margin-top: 4px; letter-spacing: 0.1em;'>
    TALENT · AI · REPUTATION
  </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style='padding: 8px 4px 16px; border-top: 1px solid rgba(29,158,117,0.15);
            border-bottom: 1px solid rgba(29,158,117,0.15); margin-bottom: 12px;'>
  <div style='font-size: 10px; color: #3d5a7a; letter-spacing: 0.1em;
              text-transform: uppercase; padding: 0 4px 8px;'>Navigation</div>
</div>
""", unsafe_allow_html=True)

# ── Main redirect ──
st.markdown("""
<div style='display:flex; flex-direction:column; align-items:center;
            justify-content:center; min-height:60vh; text-align:center;'>
  <div style='font-family: Syne, sans-serif; font-size: 52px; font-weight: 800;
              background: linear-gradient(90deg, #1D9E75, #4de8b4, #378ADD);
              -webkit-background-clip: text; -webkit-text-fill-color: transparent;
              animation: fadeUp 0.6s ease both;'>
    ⬡ Gig-to-DAO
  </div>
  <div style='font-size: 18px; color: #6b8aaa; margin: 16px 0 32px;
              animation: fadeUp 0.6s ease 0.15s both;'>
    On-Chain Talent Reputation · AI-Powered Matching
  </div>
  <div style='font-size: 14px; color: #3d5a7a; animation: fadeUp 0.6s ease 0.3s both;'>
    👈 Use the sidebar to navigate between pages
  </div>
</div>
""", unsafe_allow_html=True)
