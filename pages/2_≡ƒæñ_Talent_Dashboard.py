import streamlit as st
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import GLOBAL_CSS

st.set_page_config(page_title="Talent Dashboard · Gig-to-DAO", page_icon="👤", layout="wide")
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

st.sidebar.markdown("""
<div style='padding:12px 8px 20px;text-align:center;'>
  <div style='font-family:Syne,sans-serif;font-size:20px;font-weight:800;
              background:linear-gradient(90deg,#1D9E75,#4de8b4);
              -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
    ⬡ Gig-to-DAO
  </div>
</div>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# HEADER
# ════════════════════════════════════════════════
st.markdown("""
<div class='fade-up' style='margin-bottom:24px;'>
  <div class='section-title' style='font-size:28px;'>👤 Talent Dashboard</div>
  <div class='section-sub'>Your verified on-chain identity and AI-computed reputation</div>
</div>
""", unsafe_allow_html=True)

col_main, col_side = st.columns([1.5, 1], gap="large")

# ════════════════════════════════════════════════
# LEFT: PROFILE + SKILLS + WORK HISTORY
# ════════════════════════════════════════════════
with col_main:
    # Profile card
    st.markdown("""
    <div class='glass-card fade-up delay-1'>
      <div style='display:flex;align-items:center;gap:18px;margin-bottom:20px;'>
        <div class='avatar avatar-green' style='width:64px;height:64px;font-size:20px;'>SR</div>
        <div style='flex:1;'>
          <div style='font-family:Syne,sans-serif;font-size:20px;font-weight:700;color:#fff;'>Sourav R.</div>
          <div style='font-size:13px;color:#6b8aaa;margin-top:2px;'>Risk Analytics & ML Engineer · Mumbai, India</div>
          <div style='margin-top:8px;display:flex;gap:8px;'>
            <span class='tag tag-green'>Available</span>
            <span class='tag tag-blue'>PGDM-RBA 2026</span>
            <span class='tag tag-purple'>Top 12% Talent</span>
          </div>
        </div>
        <div style='text-align:right;'>
          <div style='font-size:11px;color:#3d5a7a;margin-bottom:4px;'>REPUTATION SCORE</div>
          <div style='font-family:Syne,sans-serif;font-size:40px;font-weight:800;
                      background:linear-gradient(90deg,#1D9E75,#4de8b4);
                      -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>84</div>
          <div style='font-size:11px;color:#3d5a7a;'>/ 100</div>
        </div>
      </div>

      <div class='bar-track'><div class='bar-fill' style='width:84%;'></div></div>

      <hr class='divider'>

      <div style='font-size:11px;color:#3d5a7a;letter-spacing:0.1em;text-transform:uppercase;margin-bottom:10px;'>Verified Skills</div>
      <div>
        <span class='tag tag-green'>Python</span>
        <span class='tag tag-green'>Machine Learning</span>
        <span class='tag tag-green'>Risk Analytics</span>
        <span class='tag tag-blue'>SQL</span>
        <span class='tag tag-blue'>Streamlit</span>
        <span class='tag tag-blue'>Pandas / NumPy</span>
        <span class='tag tag-purple'>Multi-Armed Bandit</span>
        <span class='tag tag-purple'>Bayesian Methods</span>
        <span class='tag tag-amber'>Data Visualization</span>
        <span class='tag tag-amber'>Financial Modeling</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Work history
    st.markdown("""
    <div class='glass-card fade-up delay-2'>
      <div class='section-title' style='font-size:17px;margin-bottom:4px;'>Work History</div>
      <div class='section-sub'>Verified & immutable on-chain</div>
    """, unsafe_allow_html=True)

    work = [
        ("CB", "#1D9E75", "#0a2d20", "Capstone: MAB Framework", "Welingkar Institute · Academic", "12 wks", "5.0", "₹ — / Academic"),
        ("FI", "#378ADD", "#0a1f3c", "Fintech Risk Model", "FinEdge Solutions · Freelance", "4 wks", "4.9", "₹60,000"),
        ("ST", "#7F77DD", "#130f2d", "ML Pipeline Build", "DataStart India · Gig", "6 wks", "4.7", "₹45,000"),
    ]
    for initials, col, bg, title, org, dur, rating, pay in work:
        st.markdown(f"""
        <div style='display:flex;align-items:center;gap:14px;padding:14px 0;
                    border-bottom:1px solid rgba(29,158,117,0.1);'>
          <div class='job-avatar' style='background:{bg};color:{col};border:1px solid {col}40;'>
            {initials}
          </div>
          <div style='flex:1;'>
            <div style='font-size:14px;font-weight:600;color:#fff;'>{title}</div>
            <div style='font-size:12px;color:#6b8aaa;margin-top:2px;'>{org} · {dur} · ⭐ {rating}</div>
          </div>
          <div style='text-align:right;'>
            <div style='font-size:13px;color:#4de8b4;font-weight:600;'>{pay}</div>
            <div style='font-size:10px;color:#3d5a7a;margin-top:2px;'>Completed</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# RIGHT: NFT + RADAR + BREAKDOWN
# ════════════════════════════════════════════════
with col_side:
    # NFT card
    st.markdown("""
    <div class='nft-card fade-up delay-1'>
      <div style='font-size:10px;letter-spacing:0.15em;color:#3d5a7a;
                  text-transform:uppercase;margin-bottom:12px;'>Talent NFT Identity</div>
      <div style='display:flex;align-items:center;gap:14px;'>
        <div style='width:52px;height:52px;border-radius:14px;
                    background:rgba(29,158,117,0.15);border:1px solid #1D9E75;
                    display:flex;align-items:center;justify-content:center;font-size:24px;'>
          ⬡
        </div>
        <div>
          <div style='font-family:Syne,sans-serif;font-size:16px;font-weight:700;color:#fff;'>
            Talent #1047
          </div>
          <div class='nft-hex'>0xaB4f...7e2C</div>
          <div style='font-size:10px;color:#3d5a7a;margin-top:3px;'>Soulbound · Non-transferable</div>
        </div>
      </div>
      <hr class='divider'>
      <div style='display:flex;justify-content:space-between;font-size:12px;'>
        <div><div style='color:#3d5a7a;margin-bottom:3px;'>Network</div><div style='color:#4de8b4;'>Polygon (simulated)</div></div>
        <div><div style='color:#3d5a7a;margin-bottom:3px;'>Minted</div><div style='color:#fff;'>Jan 2025</div></div>
        <div><div style='color:#3d5a7a;margin-bottom:3px;'>Gigs</div><div style='color:#fff;'>3 verified</div></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Radar chart
    categories = ['Skill Match', 'Completion', 'Peer Ratings', 'Adaptability', 'Speed', 'Communication']
    values = [90, 82, 88, 78, 85, 75]
    values_closed = values + [values[0]]
    cats_closed = categories + [categories[0]]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values_closed, theta=cats_closed, fill='toself',
        fillcolor='rgba(29,158,117,0.15)',
        line=dict(color='#1D9E75', width=2),
        marker=dict(color='#4de8b4', size=6),
        name='Your profile'
    ))
    fig.add_trace(go.Scatterpolar(
        r=[70]*7, theta=cats_closed, fill='toself',
        fillcolor='rgba(56,138,221,0.07)',
        line=dict(color='#378ADD', width=1, dash='dot'),
        name='Platform avg'
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=True, range=[0,100], tickfont=dict(color='#3d5a7a', size=9),
                            gridcolor='rgba(29,158,117,0.1)', linecolor='rgba(29,158,117,0.15)'),
            angularaxis=dict(tickfont=dict(color='#8ba8c4', size=11),
                             gridcolor='rgba(29,158,117,0.1)', linecolor='rgba(29,158,117,0.15)')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=True,
        legend=dict(font=dict(color='#6b8aaa', size=11), bgcolor='rgba(0,0,0,0)'),
        margin=dict(l=20, r=20, t=30, b=20),
        height=280,
    )
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    # Performance breakdown bars
    st.markdown("""
    <div class='glass-card fade-up delay-3'>
      <div class='section-title' style='font-size:15px;margin-bottom:16px;'>Performance Breakdown</div>
    """, unsafe_allow_html=True)

    bars = [
        ("Skill Match Rate", 90, "green"),
        ("Completion Rate", 82, "green"),
        ("Peer Ratings", 88, "green"),
        ("Experience Depth", 78, "blue"),
        ("Burnout Risk", 22, "amber"),
    ]
    for label, val, color in bars:
        color_class = f"bar-fill-{color}" if color != "green" else "bar-fill"
        risk_note = " (Low ✓)" if label == "Burnout Risk" else f" ({val}%)"
        text_color = "#f5c263" if color == "amber" else "#4de8b4" if color == "green" else "#7ab8f5"
        st.markdown(f"""
        <div style='margin-bottom:4px;display:flex;justify-content:space-between;'>
          <div style='font-size:12px;color:#8ba8c4;'>{label}</div>
          <div style='font-size:12px;color:{text_color};font-weight:600;'>{val}%</div>
        </div>
        <div class='bar-track'><div class='{color_class}' style='width:{val}%;'></div></div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Total earnings
    st.markdown("""
    <div class='metric-card fade-up delay-4' style='margin-top:14px;text-align:center;'>
      <div class='metric-label'>Total Verified Earnings</div>
      <div class='metric-value' style='font-size:28px;'>₹1,05,000</div>
      <div class='metric-delta'>Across 3 completed gigs · 22 weeks total</div>
    </div>
    """, unsafe_allow_html=True)
