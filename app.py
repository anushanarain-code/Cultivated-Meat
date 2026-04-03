import streamlit as st
import pandas as pd

# ===============================
# TITLE
# ===============================
st.title("🧫 Cultivated Meat Policy & Economics Intelligence Tool")

# CREDIT (HEADER)
st.caption("Developed by Anusha Narain | Ahimsa Fellowship (2025–26)")

mode = st.radio("Mode:", ["Single Geography", "Compare Two Geographies"])
geographies = ["India", "USA", "European Union", "Singapore", "Israel"]

# ===============================
# HOW TO READ
# ===============================
st.markdown("## 🧭 How to Read This Tool")

st.write("""
This tool helps you understand how ready different countries are for cultivated meat.

It looks at five key things:
- Regulation (are rules clear?)
- Investment (is money flowing in?)
- Market (will people buy it?)
- Infrastructure (can it be produced at scale?)
- Social acceptance (are people open to it?)

All of these are combined into a single readiness score.
""")

# ===============================
# DATA
# ===============================
data = {
    "India": {"reg_status": "Emerging", "approval": "Not defined", "precaution": "Moderate",
              "market_access": "Not available", "cost": "High", "scale": "Pilot",
              "investment": "Low", "market_potential": "Weak", "score": 2,
              "lock_in": "Strong conventional livestock dependency",
              "barriers": "Regulatory ambiguity + low investment"},
    
    "USA": {"reg_status": "Approved (limited)", "approval": "Defined (multi-agency)", "precaution": "Moderate",
            "market_access": "Limited", "cost": "High", "scale": "Early commercial",
            "investment": "High", "market_potential": "Strong", "score": 4,
            "lock_in": "Industrial meat complex",
            "barriers": "Fragmented regulatory oversight"},
    
    "European Union": {"reg_status": "Under Review", "approval": "Complex (novel food)", "precaution": "High",
                       "market_access": "Restricted", "cost": "High", "scale": "Pilot",
                       "investment": "Moderate", "market_potential": "Moderate", "score": 3,
                       "lock_in": "Policy + farmer protection frameworks",
                       "barriers": "Precautionary regulation + novel food delays"},
    
    "Singapore": {"reg_status": "Approved", "approval": "Clear", "precaution": "Moderate",
                  "market_access": "Controlled Open", "cost": "High", "scale": "Early commercial",
                  "investment": "High", "market_potential": "Strong", "score": 5,
                  "lock_in": "Low lock-in (import dependent)",
                  "barriers": "Scale constraints (small market)"},
    
    "Israel": {"reg_status": "Emerging", "approval": "Developing", "precaution": "Moderate",
               "market_access": "Early-stage", "cost": "High", "scale": "Pilot",
               "investment": "High", "market_potential": "Developing", "score": 3,
               "lock_in": "Moderate, tech-driven transition",
               "barriers": "Scaling + export dependency"}
}

political = {
    "India": "High livestock dependence + rural sensitivity",
    "USA": "Strong meat industry lobbying influence",
    "European Union": "Farmer protection + precautionary politics",
    "Singapore": "State-driven innovation model",
    "Israel": "Tech-led policy alignment"
}

social = {
    "India": "Mixed acceptance with cultural sensitivities",
    "USA": "Curious but cautious consumers",
    "European Union": "Skepticism toward novel foods",
    "Singapore": "High trust in food-tech",
    "Israel": "Strong acceptance of innovation"
}

infrastructure = {
    "India": "Limited large-scale biotech infrastructure",
    "USA": "Advanced biotech ecosystem",
    "European Union": "Strong research, slower scaling",
    "Singapore": "Government-supported infrastructure",
    "Israel": "Strong R&D, limited manufacturing scale"
}

trajectory = {
    "India": "Slow but potentially rapid if policy improves",
    "USA": "Scaling phase with regulatory refinement",
    "European Union": "Dependent on regulatory reform",
    "Singapore": "Leading but limited by market size",
    "Israel": "Innovation strong, scaling depends on exports"
}

risks = {
    "India": "Low funding and unclear regulation",
    "USA": "Regulatory complexity",
    "European Union": "Public resistance and delays",
    "Singapore": "Small domestic demand",
    "Israel": "Export dependence"
}

qual_score = {"Low":1,"Moderate":2,"High":3,"Pilot":1,"Early commercial":3,"Early-stage":2,"Weak":1,"Developing":2,"Strong":3}
infra_score = {"India":1,"USA":3,"European Union":2,"Singapore":3,"Israel":2}
social_score = {"India":2,"USA":2,"European Union":1,"Singapore":3,"Israel":3}

# ===============================
# GLOBAL RANKING
# ===============================
st.markdown("## 🌍 Global Readiness Ranking")

ranking_data = []

for geo in geographies:
    d = data[geo]
    composite = (
        d['score'] +
        qual_score[d['investment']] +
        qual_score[d['market_potential']] +
        infra_score[geo] +
        social_score[geo]
    ) / 5

    ranking_data.append({
        "Geography": geo,
        "Composite Score": round(composite,2)
    })

ranking_df = pd.DataFrame(ranking_data).sort_values(by="Composite Score", ascending=False)
st.dataframe(ranking_df, use_container_width=True)

# ===============================
# FUNCTION
# ===============================
def render_geo(geo):
    d = data[geo]

    st.subheader(f"📊 {geo} Overview")

    st.write(f"{geo} is currently in a **{d['reg_status']}** stage for cultivated meat development.")

    st.subheader("🏛️ Governance")
    st.write(f"Approval: {d['approval']} | Precaution: {d['precaution']} | Market Access: {d['market_access']}")

    st.subheader("💰 Economic Readiness")

    df = pd.DataFrame({
        "Dimension": ["Cost","Scale","Investment","Market"],
        "Score": [
            qual_score[d['cost']],
            qual_score[d['scale']],
            qual_score[d['investment']],
            qual_score[d['market_potential']]
        ]
    })
    st.bar_chart(df.set_index("Dimension"))

    st.subheader("🌐 System Context")
    st.write(f"Political: {political[geo]}")
    st.write(f"Social: {social[geo]}")
    st.write(f"Infrastructure: {infrastructure[geo]}")

    st.subheader("🚧 Constraints")
    st.write(d['barriers'])

    st.subheader("🔐 Lock-in")
    st.write(d['lock_in'])

    composite = (
        d['score'] +
        qual_score[d['investment']] +
        qual_score[d['market_potential']] +
        infra_score[geo] +
        social_score[geo]
    ) / 5

    st.subheader("📊 Readiness Score")
    st.metric("Score", round(composite,2))

    # ===============================
    # REPORT CREDIT (INSIDE INSIGHT)
    # ===============================
    st.info("This analysis was developed by Anusha Narain as part of the Ahimsa Fellowship (2025–26).")

    st.subheader("📈 Trajectory")
    st.write(trajectory[geo])

    st.subheader("⚠️ Risks")
    st.write(risks[geo])

    st.subheader("🧠 Final Take")
    st.write(f"{geo} shows mixed readiness, with progress depending on policy, investment, and infrastructure alignment.")

# ===============================
# MODE
# ===============================
if mode == "Single Geography":
    geo = st.selectbox("Select Geography", geographies)
    render_geo(geo)

else:
    col1, col2 = st.columns(2)
    g1 = col1.selectbox("Geography 1", geographies)
    g2 = col2.selectbox("Geography 2", geographies)

    with col1:
        render_geo(g1)
    with col2:
        render_geo(g2)

# ===============================
# THEORY
# ===============================
st.markdown("## 📚 Theory")

st.info("Regulatory outcomes reflect how states balance risk, innovation, and industry interests.")

# ===============================
# FOOTER CREDIT
# ===============================
st.markdown("---")
st.caption("© Anusha Narain | Ahimsa Fellowship (2025–26)")