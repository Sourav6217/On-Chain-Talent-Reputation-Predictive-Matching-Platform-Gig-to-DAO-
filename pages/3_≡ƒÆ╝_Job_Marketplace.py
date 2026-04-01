import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import GLOBAL_CSS

st.set_page_config(page_title="Job Marketplace · Gig-to-DAO", page_icon="💼", layout="wide")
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
# HEADER + FILTERS
# ════════════════════════════════════════════════
st.markdown("""
<div class='fade-up' style='margin-bottom:20px;'>
  <div class='section-title' style='font-size:28px;'>💼 Job Marketplace</div>
  <div class='section-sub'>AI-ranked gigs · Your match score shown instantly</div>
</div>
""", unsafe_allow_html=True)

fc1, fc2, fc3, fc4 = st.columns([2, 1.2, 1.2, 1])
with fc1:
    search = st.text_input("", placeholder="🔍  Search by skill, role, or company...", label_visibility="collapsed")
with fc2:
    category = st.selectbox("", ["All Categories", "Data / ML", "Risk Analytics", "Smart Contracts", "Frontend", "Backend"], label_visibility="collapsed")
with fc3:
    sort_by = st.selectbox("", ["Best Match First", "Newest", "Highest Pay", "Shortest Duration"], label_visibility="collapsed")
with fc4:
    remote_only = st.toggle("Remote only", value=False)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# JOB DATA
# ════════════════════════════════════════════════
jobs = [
    {
        "initials": "ML", "bg": "#0a1f3c", "col": "#378ADD",
        "title": "ML Engineer – Fraud Detection Model",
        "company": "FinEdge Technologies", "type": "Remote", "duration": "4–6 weeks",
        "pay": "₹60,000", "match": 92, "tags": ["Python", "scikit-learn", "Risk Analytics", "SQL"],
        "tag_colors": ["green","green","blue","blue"],
        "success_prob": 87, "risk": "Low", "posted": "2 days ago", "category": "Data / ML"
    },
    {
        "initials": "RA", "bg": "#0a2d20", "col": "#1D9E75",
        "title": "Risk Analyst – Credit Scoring Model",
        "company": "CapFirst NBFC", "type": "On-site · Mumbai", "duration": "8 weeks",
        "pay": "₹80,000", "match": 88, "tags": ["Python", "Risk Analytics", "Excel", "Logistic Regression"],
        "tag_colors": ["green","blue","amber","purple"],
        "success_prob": 83, "risk": "Low", "posted": "1 day ago", "category": "Risk Analytics"
    },
    {
        "initials": "DA", "bg": "#1a1430", "col": "#7F77DD",
        "title": "Data Analyst – Growth & Retention Dashboard",
        "company": "GrowthStack SaaS", "type": "Hybrid", "duration": "3 weeks",
        "pay": "₹30,000", "match": 78, "tags": ["SQL", "Python", "Tableau", "Pandas"],
        "tag_colors": ["blue","green","amber","green"],
        "success_prob": 74, "risk": "Low", "posted": "3 days ago", "category": "Data / ML"
    },
    {
        "initials": "QA", "bg": "#1a0e0a", "col": "#D85A30",
        "title": "Quantitative Analyst – Options Pricing",
        "company": "AlphaTrade Desk", "type": "Remote", "duration": "6 weeks",
        "pay": "₹90,000", "match": 71, "tags": ["Python", "Finance", "Black-Scholes", "NumPy"],
        "tag_colors": ["green","amber","amber","green"],
        "success_prob": 68, "risk": "Medium", "posted": "5 days ago", "category": "Risk Analytics"
    },
    {
        "initials": "SC", "bg": "#130a28", "col": "#9F7AEA",
        "title": "Smart Contract Auditor",
        "company": "DeFi Protocol Labs", "type": "Remote", "duration": "2 weeks",
        "pay": "₹45,000", "match": 51, "tags": ["Solidity", "Ethereum", "Web3"],
        "tag_colors": ["purple","purple","blue"],
        "success_prob": 48, "risk": "Medium", "posted": "1 week ago", "category": "Smart Contracts"
    },
    {
        "initials": "BI", "bg": "#0a1a0a", "col": "#48BB78",
        "title": "Business Intelligence Developer",
        "company": "RetailChain India", "type": "Hybrid · Delhi", "duration": "10 weeks",
        "pay": "₹70,000", "match": 65, "tags": ["Power BI", "SQL", "DAX", "Python"],
        "tag_colors": ["blue","blue","green","green"],
        "success_prob": 61, "risk": "Low", "posted": "4 days ago", "category": "Data / ML"
    },
]

# Filter
filtered = jobs
if search:
    q = search.lower()
    filtered = [j for j in filtered if q in j["title"].lower() or any(q in t.lower() for t in j["tags"])]
if category != "All Categories":
    filtered = [j for j in filtered if j["category"] == category]
if remote_only:
    filtered = [j for j in filtered if "Remote" in j["type"]]
if sort_by == "Highest Pay":
    filtered = sorted(filtered, key=lambda j: int(j["pay"].replace("₹","").replace(",","")), reverse=True)
elif sort_by == "Best Match First":
    filtered = sorted(filtered, key=lambda j: j["match"], reverse=True)

st.markdown(f"""
<div style='font-size:12px;color:#3d5a7a;margin-bottom:16px;'>
  Showing <span style='color:#4de8b4;font-weight:600;'>{len(filtered)}</span> gigs matched to your profile
</div>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════════
# JOB CARDS
# ════════════════════════════════════════════════
TAG_COLOR_MAP = {
    "green": "tag-green", "blue": "tag-blue",
    "amber": "tag-amber", "purple": "tag-purple", "red": "tag-red"
}
SCORE_CLASS = lambda s: "score-high" if s>=80 else "score-medium" if s>=60 else "score-low"
RISK_CLASS  = lambda r: "risk-low" if r=="Low" else "risk-med" if r=="Medium" else "risk-high"

for i, job in enumerate(filtered):
    tags_html = "".join(
        f"<span class='tag {TAG_COLOR_MAP[c]}'>{t}</span>"
        for t, c in zip(job["tags"], job["tag_colors"])
    )
    delay = f"{0.05*i:.2f}s"
    sc = SCORE_CLASS(job["match"])
    rc = RISK_CLASS(job["risk"])
    bar_color = "#1D9E75" if job["match"]>=80 else "#EF9F27" if job["match"]>=60 else "#E24B4A"

    st.markdown(f"""
    <div class='glass-card fade-up' style='animation-delay:{delay};padding:20px 24px;margin-bottom:14px;'>
      <div style='display:flex;align-items:flex-start;gap:16px;'>

        <div class='job-avatar' style='background:{job["bg"]};color:{job["col"]};
                     border:1px solid {job["col"]}50;width:52px;height:52px;font-size:15px;'>
          {job["initials"]}
        </div>

        <div style='flex:1;min-width:0;'>
          <div style='display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:4px;'>
            <div style='font-family:Syne,sans-serif;font-size:16px;font-weight:700;color:#fff;'>
              {job["title"]}
            </div>
          </div>
          <div style='font-size:12px;color:#6b8aaa;margin-bottom:10px;'>
            {job["company"]} · {job["type"]} · {job["duration"]} · {job["posted"]}
          </div>
          <div>{tags_html}</div>

          <div style='margin-top:12px;display:flex;align-items:center;gap:10px;'>
            <div style='flex:1;max-width:200px;'>
              <div style='display:flex;justify-content:space-between;font-size:10px;color:#3d5a7a;margin-bottom:3px;'>
                <span>AI Match Score</span><span style='color:{bar_color};'>{job["match"]}%</span>
              </div>
              <div class='bar-track' style='margin:0;'>
                <div class='bar-fill' style='width:{job["match"]}%;background:{bar_color};'></div>
              </div>
            </div>
            <div style='font-size:11px;color:#6b8aaa;'>
              Success prob: <span style='color:#fff;font-weight:600;'>{job["success_prob"]}%</span>
            </div>
            <div class='{rc}'>{job["risk"]} risk</div>
          </div>
        </div>

        <div style='text-align:right;flex-shrink:0;display:flex;flex-direction:column;gap:8px;align-items:flex-end;'>
          <div style='font-family:Syne,sans-serif;font-size:18px;font-weight:700;color:#fff;'>{job["pay"]}</div>
          <div class='score-pill {sc}'>{job["match"]}% match</div>
          <div style='font-size:11px;color:#3d5a7a;cursor:pointer;
                      border:1px solid rgba(29,158,117,0.25);padding:4px 12px;
                      border-radius:50px;color:#4de8b4;'>
            View full match →
          </div>
        </div>

      </div>
    </div>
    """, unsafe_allow_html=True)

if not filtered:
    st.markdown("""
    <div style='text-align:center;padding:60px;color:#3d5a7a;'>
      <div style='font-size:32px;margin-bottom:12px;'>🔍</div>
      <div style='font-size:16px;'>No gigs match your filters.</div>
      <div style='font-size:13px;margin-top:6px;'>Try clearing filters or broadening your search.</div>
    </div>
    """, unsafe_allow_html=True)
