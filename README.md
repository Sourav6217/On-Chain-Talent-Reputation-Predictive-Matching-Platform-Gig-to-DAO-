# ⬡ Gig-to-DAO · On-Chain Talent Reputation & AI Matching Platform

A **college capstone-ready** Streamlit app demonstrating:
- Blockchain-verified talent identity (Soulbound NFT simulation)
- AI-powered job matching with weighted scoring
- Predictive success probability & burnout risk detection
- Interactive dashboards with Plotly charts & animations

---

## 🚀 Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch the app
streamlit run app.py
```

Then open: **http://localhost:8501**

---

## 📁 Project Structure

```
gig_to_dao/
│
├── app.py                        ← Main entry (landing page)
├── styles.py                     ← Shared CSS (dark theme + animations)
├── requirements.txt
│
└── pages/
    ├── 1_🏠_Home.py              ← Hero, metrics, how-it-works
    ├── 2_👤_Talent_Dashboard.py  ← Profile, NFT ID, radar chart, rep score
    ├── 3_💼_Job_Marketplace.py   ← Filterable gig listings with match scores
    └── 4_🎯_Matching_Dashboard.py← AI gauge, score breakdown, candidate ranking
```

---

## 🌐 Deploy to Streamlit Cloud (Free)

1. Push this folder to a GitHub repo
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo → set **main file**: `app.py`
4. Click **Deploy** — live in ~2 minutes ✅

---

## 🎤 Pitch Angle

> *"We replace inflated CVs with tamper-proof on-chain reputation.  
> Our AI predicts job success — not just keyword matches.  
> Hire smarter. Get hired faster."*

### Innovation Stack:
| Layer | Tech | Purpose |
|-------|------|---------|
| Identity | Soulbound NFT (simulated) | Tamper-proof, portable reputation |
| Matching | Weighted ML model | Skill + Experience + Ratings + Completion |
| Prediction | Logistic regression (extendable) | Success probability & burnout risk |
| UX | Streamlit + Plotly | Interactive, demo-ready dashboard |

---

## 📊 Matching Formula

```
Match Score = 0.4 × Skill Match
            + 0.3 × Experience Fit
            + 0.2 × Peer Ratings
            + 0.1 × Completion Rate
```

*Extend with: logistic regression for success probability, k-means clustering for talent grouping.*
