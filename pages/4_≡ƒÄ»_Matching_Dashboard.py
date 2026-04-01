import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import GLOBAL_CSS

st.set_page_config(page_title="Matching Dashboard · Gig-to-DAO", page_icon="🎯", layout="wide")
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
<div class='fade-up' style='margin-bottom:6px;'>
  <div class='section-title' style='font-size:28px;'>🎯 Matching Dashboard</div>
</div>
""", unsafe_allow_html=True)

# Job selector
job_options = [
    "ML Engineer – Fraud Detection Model (FinEdge Technologies)",
    "Risk Analyst – Credit Scoring Model (CapFirst NBFC)",
    "Data Analyst – Growth Dashboard (GrowthStack SaaS)",
    "Quantitative Analyst – Options Pricing (AlphaTrade Desk)",
]
selected_job = st.selectbox("Analysing match for:", job_options, label_visibility="visible")

# Job-specific data
job_data = {
    job_options[0]: dict(
        match=92, success=87, risk="Low", risk_pct=18,
        factors={"Skill Match": 95, "Experience Fit": 88, "Peer Ratings": 90, "Completion Rate": 82},
        weights={"Skill Match": 0.4, "Experience Fit": 0.3, "Peer Ratings": 0.2, "Completion Rate": 0.1},
        candidates=[
            ("SR", "green",  "Sourav R.",   "Risk Analytics", 3, 92),
            ("PK", "blue",   "Priya K.",    "ML Engineer",    7, 85),
            ("AM", "amber",  "Arjun M.",    "Data Science",   5, 71),
            ("NS", "purple", "Neha S.",     "Analytics",      2, 63),
            ("VT", "green",  "Vikram T.",   "ML / DL",        4, 58),
        ],
        ai_note="Sourav R. is a strong fit based on verified risk analytics experience and high completion history. Above-threshold success probability and low burnout risk confirm capacity for this engagement.",
    ),
    job_options[1]: dict(
        match=88, success=83, risk="Low", risk_pct=21,
        factors={"Skill Match": 91, "Experience Fit": 85, "Peer Ratings": 88, "Completion Rate": 82},
        weights={"Skill Match": 0.4, "Experience Fit": 0.3, "Peer Ratings": 0.2, "Completion Rate": 0.1},
        candidates=[
            ("SR", "green",  "Sourav R.",   "Risk Analytics", 3, 88),
            ("RC", "blue",   "Rohit C.",    "Credit Risk",    6, 81),
            ("AM", "amber",  "Arjun M.",    "Data Science",   5, 65),
            ("LK", "purple", "Lakshmi K.",  "Finance",        4, 59),
        ],
        ai_note="Sourav R. shows strong alignment with credit risk modeling requirements. Experience in MAB-based risk systems directly maps to this role's analytical needs.",
    ),
    job_options[2]: dict(
        match=78, success=74, risk="Low", risk_pct=15,
        factors={"Skill Match": 82, "Experience Fit": 74, "Peer Ratings": 88, "Completion Rate": 82},
        weights={"Skill Match": 0.4, "Experience Fit": 0.3, "Peer Ratings": 0.2, "Completion Rate": 0.1},
        candidates=[
            ("SR", "green",  "Sourav R.",   "Risk Analytics", 3, 78),
            ("PK", "blue",   "Priya K.",    "ML Engineer",    7, 80),
            ("JM", "amber",  "Jay M.",      "BI / Analytics", 9, 76),
            ("AM", "purple", "Arjun M.",    "Data Science",   5, 69),
        ],
        ai_note="Good fit, though experience in dashboard-specific tools (Tableau, Power BI) is lighter compared to analytics peers. Strong Python and SQL scores compensate.",
    ),
    job_options[3]: dict(
        match=71, success=68, risk="Medium", risk_pct=38,
        factors={"Skill Match": 74, "Experience Fit": 68, "Peer Ratings": 88, "Completion Rate": 82},
        weights={"Skill Match": 0.4, "Experience Fit": 0.3, "Peer Ratings": 0.2, "Completion Rate": 0.1},
        candidates=[
            ("SR", "green",  "Sourav R.",   "Risk Analytics", 3, 71),
            ("KP", "blue",   "Kartik P.",   "Quant Finance",  8, 91),
            ("RB", "amber",  "Rahul B.",    "Derivatives",   10, 84),
            ("NS", "purple", "Neha S.",     "Analytics",      2, 55),
        ],
        ai_note="Moderate match. Quantitative finance domain knowledge is present but derivatives pricing experience is limited. Recommend upskilling in options Greeks before applying.",
    ),
}

jd = job_data[selected_job]
SCORE_CLASS = lambda s: ("score-high" if s>=80 else "score-medium" if s>=60 else "score-low")
bar_col = "#1D9E75" if jd["match"]>=80 else "#EF9F27" if jd["match"]>=60 else "#E24B4A"

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# TOP METRIC ROW
# ════════════════════════════════════════════════
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(f"""
    <div class='metric-card' style='text-align:center;'>
      <div class='metric-label'>AI Match Score</div>
      <div class='metric-value' style='font-size:36px;
            background:linear-gradient(90deg,{bar_col},{"#4de8b4" if jd["match"]>=80 else "#f5c263"});
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
        {jd["match"]}%
      </div>
      <div class='metric-delta'>Top {100-jd["match"]+8}% of applicants</div>
    </div>
    """, unsafe_allow_html=True)
with m2:
    st.markdown(f"""
    <div class='metric-card' style='text-align:center;'>
      <div class='metric-label'>Success Probability</div>
      <div class='metric-value' style='font-size:36px;color:#fff;'>{jd["success"]}%</div>
      <div class='metric-delta'>On-time delivery forecast</div>
    </div>
    """, unsafe_allow_html=True)
with m3:
    risk_col = "#4de8b4" if jd["risk"]=="Low" else "#f5c263"
    st.markdown(f"""
    <div class='metric-card' style='text-align:center;'>
      <div class='metric-label'>Risk Level</div>
      <div class='metric-value' style='font-size:30px;color:{risk_col};'>{jd["risk"]}</div>
      <div class='metric-delta'>Burnout probability: {jd["risk_pct"]}%</div>
    </div>
    """, unsafe_allow_html=True)
with m4:
    rank = next(i+1 for i, c in enumerate(sorted(jd["candidates"], key=lambda x: x[5], reverse=True)) if c[0]=="SR")
    st.markdown(f"""
    <div class='metric-card' style='text-align:center;'>
      <div class='metric-label'>Candidate Rank</div>
      <div class='metric-value' style='font-size:36px;color:#fff;'>#{rank}</div>
      <div class='metric-delta'>Out of {len(jd["candidates"])} applicants</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# MAIN: CHARTS + BREAKDOWN
# ════════════════════════════════════════════════
col_l, col_r = st.columns([1.2, 1], gap="large")

with col_l:
    # Gauge chart
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=jd["match"],
        domain={'x': [0,1], 'y': [0,1]},
        title={'text': "Overall Match Score", 'font': {'color': '#8ba8c4', 'size': 14}},
        number={'font': {'color': '#ffffff', 'size': 48, 'family': 'Syne'}, 'suffix': '%'},
        gauge={
            'axis': {'range': [0, 100], 'tickcolor': '#3d5a7a', 'tickfont': {'color': '#3d5a7a', 'size': 11}},
            'bar': {'color': bar_col, 'thickness': 0.25},
            'bgcolor': 'rgba(0,0,0,0)',
            'bordercolor': 'rgba(0,0,0,0)',
            'steps': [
                {'range': [0, 60],  'color': 'rgba(226,75,74,0.1)'},
                {'range': [60, 80], 'color': 'rgba(239,159,39,0.1)'},
                {'range': [80, 100],'color': 'rgba(29,158,117,0.1)'},
            ],
            'threshold': {
                'line': {'color': '#4de8b4', 'width': 2},
                'thickness': 0.75,
                'value': jd["match"]
            }
        }
    ))
    fig_gauge.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=240,
        margin=dict(l=20, r=20, t=40, b=0),
        font=dict(color='#8ba8c4')
    )
    st.plotly_chart(fig_gauge, use_container_width=True, config={'displayModeBar': False})

    # Factor breakdown bars + weighted formula
    st.markdown("""
    <div class='glass-card fade-up delay-2'>
      <div style='font-size:15px;font-weight:600;color:#fff;font-family:Syne,sans-serif;margin-bottom:16px;'>
        Score Breakdown
      </div>
    """, unsafe_allow_html=True)

    for factor, score in jd["factors"].items():
        weight = jd["weights"][factor]
        bar_c = "#1D9E75" if score>=80 else "#EF9F27" if score>=60 else "#E24B4A"
        st.markdown(f"""
        <div style='margin-bottom:12px;'>
          <div style='display:flex;justify-content:space-between;margin-bottom:4px;'>
            <div style='font-size:12px;color:#8ba8c4;'>
              {factor}
              <span style='color:#3d5a7a;font-size:10px;margin-left:6px;'>weight: {int(weight*100)}%</span>
            </div>
            <div style='font-size:13px;color:#fff;font-weight:600;'>{score}%</div>
          </div>
          <div class='bar-track' style='margin:0;'>
            <div class='bar-fill' style='width:{score}%;background:{bar_c};'></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # Weighted score computation displayed
    parts = " + ".join(f"{int(w*100)}%×{s}%" for (f,s), (_,w) in zip(jd["factors"].items(), jd["weights"].items()))
    st.markdown(f"""
    <div class='formula-box' style='margin-top:16px;'>
      <div style='color:#6b8aaa;font-size:11px;margin-bottom:6px;letter-spacing:0.05em;'>WEIGHTED FORMULA</div>
      <div>
        <span class='hl'>Match Score</span> = 0.4×Skill + 0.3×Experience + 0.2×Ratings + 0.1×Completion
      </div>
      <div style='margin-top:6px;color:#1D9E75;'>
        = 0.4×{jd["factors"]["Skill Match"]} + 0.3×{jd["factors"]["Experience Fit"]} + 0.2×{jd["factors"]["Peer Ratings"]} + 0.1×{jd["factors"]["Completion Rate"]}
        = <span class='hl'>{jd["match"]}%</span>
      </div>
    </div>
    </div>
    """, unsafe_allow_html=True)

with col_r:
    # Horizontal bar: candidate comparison
    cands_sorted = sorted(jd["candidates"], key=lambda x: x[5], reverse=True)
    names  = [c[2] for c in cands_sorted]
    scores = [c[5] for c in cands_sorted]
    colors = ["#1D9E75" if n.startswith("Sourav") else "#2d5a8a" for n in names]

    fig_bar = go.Figure(go.Bar(
        x=scores, y=names, orientation='h',
        marker=dict(
            color=colors,
            line=dict(color='rgba(0,0,0,0)', width=0)
        ),
        text=[f"{s}%" for s in scores],
        textposition='inside',
        textfont=dict(color='white', size=12, family='Syne'),
        hovertemplate='%{y}: %{x}%<extra></extra>'
    ))
    fig_bar.add_vline(x=75, line_dash="dot", line_color="#3d5a7a", line_width=1,
                      annotation_text="Threshold (75%)",
                      annotation_font_color="#3d5a7a", annotation_font_size=10)
    fig_bar.update_layout(
        title=dict(text="Candidate Comparison", font=dict(color='#8ba8c4', size=14)),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(range=[0,100], tickfont=dict(color='#3d5a7a', size=10),
                   gridcolor='rgba(255,255,255,0.05)', zerolinecolor='rgba(0,0,0,0)'),
        yaxis=dict(tickfont=dict(color='#c8d8e8', size=12)),
        margin=dict(l=0, r=20, t=40, b=20),
        height=240,
        bargap=0.3,
    )
    st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})

    # Candidate detail list
    st.markdown("""
    <div class='glass-card fade-up delay-2'>
      <div style='font-size:15px;font-weight:600;color:#fff;font-family:Syne,sans-serif;margin-bottom:14px;'>
        Ranked Applicants
      </div>
    """, unsafe_allow_html=True)

    AVATAR_COLORS = {
        "green":  ("rgba(29,158,117,0.2)",  "#4de8b4",  "rgba(29,158,117,0.5)"),
        "blue":   ("rgba(56,138,221,0.2)",  "#7ab8f5",  "rgba(56,138,221,0.5)"),
        "amber":  ("rgba(239,159,39,0.2)",  "#f5c263",  "rgba(239,159,39,0.5)"),
        "purple": ("rgba(127,119,221,0.2)", "#b3aeef", "rgba(127,119,221,0.5)"),
    }

    for rank_i, (initials, color, name, role, gigs, score) in enumerate(cands_sorted, 1):
        is_you = initials == "SR"
        bg, fg, border = AVATAR_COLORS[color]
        sc_cls = SCORE_CLASS(score)
        you_badge = "<span class='tag tag-green' style='padding:2px 8px;font-size:9px;'>YOU</span>" if is_you else ""
        st.markdown(f"""
        <div class='cand-row' style='{"background:rgba(29,158,117,0.06);border-radius:10px;padding:10px 8px;margin:-2px -4px;" if is_you else ""}'>
          <div style='font-size:12px;color:#3d5a7a;width:18px;text-align:center;font-family:Syne,sans-serif;'>
            {rank_i}
          </div>
          <div style='width:36px;height:36px;border-radius:50%;background:{bg};
                      border:1px solid {border};display:flex;align-items:center;
                      justify-content:center;font-weight:700;font-size:12px;
                      color:{fg};flex-shrink:0;font-family:Syne,sans-serif;'>
            {initials}
          </div>
          <div style='flex:1;min-width:0;'>
            <div style='font-size:13px;font-weight:600;color:#fff;display:flex;align-items:center;gap:6px;'>
              {name} {you_badge}
            </div>
            <div style='font-size:11px;color:#6b8aaa;'>{role} · {gigs} gigs</div>
          </div>
          <div class='score-pill {sc_cls}' style='font-size:12px;'>{score}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # AI recommendation
    st.markdown(f"""
    <div class='glass-card fade-up delay-3' style='margin-top:14px;border-color:rgba(29,158,117,0.4);'>
      <div style='display:flex;align-items:center;gap:10px;margin-bottom:12px;'>
        <div style='font-size:20px;'>🤖</div>
        <div style='font-family:Syne,sans-serif;font-size:14px;font-weight:700;color:#fff;'>AI Recommendation</div>
      </div>
      <div style='font-size:13px;color:#8ba8c4;line-height:1.7;margin-bottom:16px;'>{jd["ai_note"]}</div>
      <div style='display:flex;gap:10px;'>
        <div class='risk-{"low" if jd["risk"]=="Low" else "med"}'>{jd["risk"]} risk</div>
        <div style='font-size:12px;color:#3d5a7a;display:flex;align-items:center;'>
          Success forecast: <span style='color:#4de8b4;margin-left:4px;font-weight:600;'>{jd["success"]}%</span>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# RADAR: skill gap analysis
# ════════════════════════════════════════════════
st.markdown("""
<div class='glass-card fade-up'>
  <div class='section-title' style='font-size:17px;margin-bottom:4px;'>Skill Gap Analysis</div>
  <div class='section-sub'>Your profile vs. job requirements</div>
""", unsafe_allow_html=True)

cats = ['Python / ML', 'Risk Modeling', 'SQL / Data', 'Communication', 'Domain Knowledge', 'Delivery Speed']
talent = [90, 88, 85, 75, 82, 80]
required = [85, 90, 80, 70, 85, 75]

fig_radar = go.Figure()
fig_radar.add_trace(go.Scatterpolar(
    r=talent + [talent[0]], theta=cats + [cats[0]], fill='toself',
    fillcolor='rgba(29,158,117,0.18)',
    line=dict(color='#1D9E75', width=2.5),
    marker=dict(color='#4de8b4', size=7),
    name='Your Profile'
))
fig_radar.add_trace(go.Scatterpolar(
    r=required + [required[0]], theta=cats + [cats[0]], fill='toself',
    fillcolor='rgba(56,138,221,0.1)',
    line=dict(color='#378ADD', width=1.5, dash='dash'),
    marker=dict(color='#7ab8f5', size=5),
    name='Job Requirements'
))
fig_radar.update_layout(
    polar=dict(
        bgcolor='rgba(0,0,0,0)',
        radialaxis=dict(visible=True, range=[0,100], tickfont=dict(color='#3d5a7a', size=9),
                        gridcolor='rgba(29,158,117,0.1)', linecolor='rgba(29,158,117,0.12)'),
        angularaxis=dict(tickfont=dict(color='#8ba8c4', size=12),
                         gridcolor='rgba(29,158,117,0.1)')
    ),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    showlegend=True,
    legend=dict(font=dict(color='#6b8aaa', size=12), bgcolor='rgba(0,0,0,0)',
                orientation='h', yanchor='bottom', y=-0.15, xanchor='center', x=0.5),
    margin=dict(l=40, r=40, t=20, b=40),
    height=320,
)
st.plotly_chart(fig_radar, use_container_width=True, config={'displayModeBar': False})
st.markdown("</div>", unsafe_allow_html=True)
