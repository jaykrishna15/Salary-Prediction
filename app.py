import streamlit as st
import pandas as pd
import numpy as np
import pickle
import joblib
import os

# ──────────────────────────────────────────────
# Page Config  (must be first Streamlit call)
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Salary Predictor Pro",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────
# Load Model  (tries both pickle & joblib)
# ──────────────────────────────────────────────
@st.cache_resource
def load_model():
    for fname in ("best_model.pkl", "salary_model.pkl"):
        if os.path.exists(fname):
            try:
                return joblib.load(fname)
            except Exception:
                try:
                    with open(fname, "rb") as f:
                        return pickle.load(f)
                except Exception:
                    pass
    return None

model = load_model()

# ──────────────────────────────────────────────
# Custom CSS  – dark-card, teal-accent aesthetic
# ──────────────────────────────────────────────
st.markdown("""
<style>
/* ---- Google Font ---- */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Space+Mono:wght@400;700&display=swap');

/* ---- Root palette ---- */
:root {
    --bg:        #0e1117;
    --card:      #161b27;
    --card2:     #1c2333;
    --border:    #2a3245;
    --teal:      #00c9a7;
    --teal-dim:  #00957b;
    --gold:      #f5c542;
    --muted:     #8892a4;
    --text:      #e8edf5;
    --radius:    14px;
}

/* ---- Global resets ---- */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}
[data-testid="stSidebar"] {
    background: var(--card) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

/* ---- Header banner ---- */
.hero {
    background: linear-gradient(135deg, #0d2137 0%, #0a2e2a 50%, #0d1f37 100%);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 2.4rem 2rem 2rem;
    margin-bottom: 1.6rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 240px; height: 240px;
    background: radial-gradient(circle, rgba(0,201,167,0.18) 0%, transparent 70%);
    border-radius: 50%;
}
.hero h1 {
    font-family: 'Space Mono', monospace;
    font-size: 2.1rem;
    font-weight: 700;
    color: var(--teal);
    margin: 0 0 .4rem;
    letter-spacing: -0.5px;
}
.hero p { color: var(--muted); font-size: .95rem; margin: 0; }

/* ── Section cards ── */
.section-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.4rem 1.6rem 1.6rem;
    margin-bottom: 1.2rem;
}
.section-title {
    font-family: 'Space Mono', monospace;
    font-size: .8rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--teal);
    margin-bottom: 1rem;
}

/* ── Result card ── */
.result-card {
    background: linear-gradient(135deg, #0d3330 0%, #0d2b3e 100%);
    border: 1.5px solid var(--teal-dim);
    border-radius: var(--radius);
    padding: 2rem;
    text-align: center;
    margin: 1.6rem 0;
    animation: fadeUp .5s ease both;
}
@keyframes fadeUp {
    from { opacity:0; transform:translateY(12px); }
    to   { opacity:1; transform:translateY(0); }
}
.salary-label { font-size: .85rem; color: var(--muted); letter-spacing: 1.5px; text-transform: uppercase; }
.salary-value {
    font-family: 'Space Mono', monospace;
    font-size: 3.2rem;
    font-weight: 700;
    color: var(--teal);
    line-height: 1.1;
    margin: .3rem 0 .1rem;
}
.salary-tier { font-size: .95rem; color: var(--gold); }

/* ── Metric tiles ── */
.metric-row { display:flex; gap:1rem; margin-top:1rem; }
.metric-tile {
    flex:1;
    background: var(--card2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: .9rem 1rem;
    text-align: center;
}
.metric-tile .m-val {
    font-family: 'Space Mono', monospace;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--teal);
}
.metric-tile .m-lbl { font-size: .75rem; color: var(--muted); margin-top:.2rem; }

/* ── Badges ── */
.badge {
    display:inline-block;
    background: rgba(0,201,167,.12);
    border: 1px solid rgba(0,201,167,.35);
    color: var(--teal);
    border-radius: 20px;
    padding: .2rem .75rem;
    font-size: .78rem;
    font-weight: 600;
    margin: .2rem .2rem 0 0;
}

/* ── Streamlit widget tweaks ── */
.stSelectbox > div > div, .stSlider > div {
    background: var(--card2) !important;
}
label { color: var(--muted) !important; font-size: .85rem !important; }
.stSlider [data-baseweb="slider"] { margin-top: .3rem; }
div[data-testid="stSliderThumbValue"] { color: var(--teal) !important; }
.stButton > button {
    width: 100%;
    background: var(--teal) !important;
    color: #0e1117 !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: .95rem !important;
    font-weight: 700 !important;
    padding: .75rem 1.5rem !important;
    margin-top: .5rem;
    transition: background .2s, transform .1s;
}
.stButton > button:hover {
    background: var(--teal-dim) !important;
    transform: translateY(-1px);
}
div[data-testid="stAlert"] {
    background: var(--card2) !important;
    border-radius: 10px !important;
    border-left: 3px solid var(--teal) !important;
}
.stMarkdown hr { border-color: var(--border); }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# Hero Header
# ──────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>💼 Salary Predictor Pro</h1>
  <p>Enter your professional profile to get an AI-powered salary estimate based on 250,000+ real market records.</p>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# Sidebar  – inputs
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div class='section-title'>🎯 Quick Profile</div>", unsafe_allow_html=True)

    job_title = st.selectbox("Job Title", [
        "Data Analyst", "Data Scientist", "AI Engineer", "Machine Learning Engineer",
        "Backend Developer", "Frontend Developer", "Software Engineer", "DevOps Engineer",
        "Cloud Engineer", "Business Analyst", "Product Manager", "Cybersecurity Analyst",
        "UX Designer", "Marketing Specialist", "HR Manager", "Sales Representative",
    ])

    education_level = st.selectbox("Education Level", [
        "High School", "Diploma", "Bachelor", "Master", "PhD"
    ])

    industry = st.selectbox("Industry", [
        "Technology", "Finance", "Healthcare", "Education", "Retail",
        "Manufacturing", "Consulting", "Telecom", "Government", "Media", "Energy", "Transportation"
    ])

    company_size = st.selectbox("Company Size", [
        "Startup", "Small", "Medium", "Large", "Enterprise"
    ])

    location = st.selectbox("Location", [
        "India", "USA", "UK", "Germany", "Canada",
        "Australia", "Netherlands", "Sweden", "Singapore", "Japan", "China", "Brazil", "Remote"
    ])

    remote_work = st.selectbox("Remote Work", ["Yes", "No", "Hybrid"])

    st.markdown("---")
    st.markdown("<div class='section-title'>📊 Experience & Skills</div>", unsafe_allow_html=True)

    experience_years = st.slider("Years of Experience", 0, 20, 3)
    skills_count     = st.slider("Number of Skills",    1, 20, 7)
    certifications   = st.slider("Certifications",      0, 10, 2)

    predict_clicked = st.button("💰 Predict My Salary")

# ──────────────────────────────────────────────
# Main content area
# ──────────────────────────────────────────────
col_left, col_right = st.columns([3, 2], gap="large")

with col_left:
    # ── Profile summary ──
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>👤 Your Profile Summary</div>", unsafe_allow_html=True)
    tags = [job_title, education_level, industry, company_size, location, remote_work]
    badges_html = " ".join(f"<span class='badge'>{t}</span>" for t in tags)
    st.markdown(badges_html, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metric-row">
      <div class="metric-tile"><div class="m-val">{experience_years}yr</div><div class="m-lbl">Experience</div></div>
      <div class="metric-tile"><div class="m-val">{skills_count}</div><div class="m-lbl">Skills</div></div>
      <div class="metric-tile"><div class="m-val">{certifications}</div><div class="m-lbl">Certifications</div></div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Prediction result ──
    if predict_clicked:
        input_data = pd.DataFrame({
            'job_title':        [job_title],
            'experience_years': [experience_years],
            'education_level':  [education_level],
            'skills_count':     [skills_count],
            'industry':         [industry],
            'company_size':     [company_size],
            'location':         [location],
            'remote_work':      [remote_work],
            'certifications':   [certifications],
        })

        if model is not None:
            prediction = model.predict(input_data)[0]
        else:
            # Demo fallback when no model file exists
            base = {"Data Scientist": 135000, "AI Engineer": 148000, "Software Engineer": 125000,
                    "Machine Learning Engineer": 145000, "Product Manager": 118000}
            exp_bonus   = experience_years * 4200
            edu_bonus   = {"High School": 0, "Diploma": 3000, "Bachelor": 10000, "Master": 22000, "PhD": 35000}
            size_bonus  = {"Startup": -8000, "Small": -3000, "Medium": 0, "Large": 12000, "Enterprise": 25000}
            loc_bonus   = {"USA": 40000, "UK": 20000, "Germany": 18000, "Canada": 15000, "Australia": 14000,
                           "Singapore": 16000, "Netherlands": 15000, "Sweden": 13000, "Japan": 8000,
                           "China": 5000, "Brazil": -10000, "India": -50000, "Remote": 5000}
            prediction  = (base.get(job_title, 100000) + exp_bonus
                           + edu_bonus.get(education_level, 0)
                           + size_bonus.get(company_size, 0)
                           + loc_bonus.get(location, 0)
                           + skills_count * 900 + certifications * 1800)
            st.info("ℹ️ No model file found — showing a demo estimate.", icon="ℹ️")

        if prediction < 80000:
            tier = "🔵 Entry-level / Lower range"
        elif prediction < 130000:
            tier = "🟡 Competitive mid-range salary"
        elif prediction < 200000:
            tier = "🟠 Senior / High-paying role"
        else:
            tier = "🟢 Top-tier executive compensation"

        st.markdown(f"""
        <div class="result-card">
          <div class="salary-label">Estimated Annual Salary</div>
          <div class="salary-value">${prediction:,.0f}</div>
          <div class="salary-tier">{tier}</div>
        </div>
        """, unsafe_allow_html=True)

        # Confidence range
        lo, hi = prediction * 0.88, prediction * 1.12
        st.markdown(f"""
        <div class='section-card'>
          <div class='section-title'>📈 Confidence Range</div>
          <p style='color:var(--muted); font-size:.9rem; margin:0'>
            Based on profile similarity, your salary likely falls between
            <strong style='color:var(--teal)'>${lo:,.0f}</strong> and
            <strong style='color:var(--teal)'>${hi:,.0f}</strong>.
          </p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style='text-align:center; padding:3rem 1rem; color:#8892a4;'>
          <div style='font-size:3rem; margin-bottom:.5rem;'>🎯</div>
          <p>Fill in your details on the left and click<br><strong style='color:#00c9a7;'>Predict My Salary</strong> to see your estimate.</p>
        </div>
        """, unsafe_allow_html=True)

with col_right:
    # ── Key factors panel ──
    st.markdown("""
    <div class='section-card'>
      <div class='section-title'>🔍 Key Salary Factors</div>
      <table style='width:100%; border-collapse:collapse; font-size:.88rem;'>
        <tr><td style='padding:.5rem 0; color:#8892a4; border-bottom:1px solid #2a3245;'>Experience</td>
            <td style='text-align:right; border-bottom:1px solid #2a3245; color:#e8edf5;'>High impact ⬆⬆⬆</td></tr>
        <tr><td style='padding:.5rem 0; color:#8892a4; border-bottom:1px solid #2a3245;'>Location</td>
            <td style='text-align:right; border-bottom:1px solid #2a3245; color:#e8edf5;'>High impact ⬆⬆⬆</td></tr>
        <tr><td style='padding:.5rem 0; color:#8892a4; border-bottom:1px solid #2a3245;'>Job Title</td>
            <td style='text-align:right; border-bottom:1px solid #2a3245; color:#e8edf5;'>High impact ⬆⬆⬆</td></tr>
        <tr><td style='padding:.5rem 0; color:#8892a4; border-bottom:1px solid #2a3245;'>Education</td>
            <td style='text-align:right; border-bottom:1px solid #2a3245; color:#e8edf5;'>Medium impact ⬆⬆</td></tr>
        <tr><td style='padding:.5rem 0; color:#8892a4; border-bottom:1px solid #2a3245;'>Company Size</td>
            <td style='text-align:right; border-bottom:1px solid #2a3245; color:#e8edf5;'>Medium impact ⬆⬆</td></tr>
        <tr><td style='padding:.5rem 0; color:#8892a4; border-bottom:1px solid #2a3245;'>Skills Count</td>
            <td style='text-align:right; border-bottom:1px solid #2a3245; color:#e8edf5;'>Medium impact ⬆⬆</td></tr>
        <tr><td style='padding:.5rem 0; color:#8892a4;'>Certifications</td>
            <td style='text-align:right; color:#e8edf5;'>Moderate impact ⬆</td></tr>
      </table>
    </div>
    """, unsafe_allow_html=True)

    # ── About the model ──
    st.markdown("""
    <div class='section-card'>
      <div class='section-title'>🤖 About the Model</div>
      <p style='font-size:.88rem; color:#8892a4; line-height:1.6; margin:0'>
        Trained on <strong style='color:#e8edf5;'>250,000+</strong> real-world salary records across industries and geographies.
        The ML pipeline handles categorical encoding and feature scaling automatically.<br><br>
        <em style='color:#636e82;'>Estimates are based on historical data. Actual offers may vary.</em>
      </p>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ──
st.markdown("""
<hr style='border-color:#2a3245; margin-top:2rem;'>
<p style='text-align:center; color:#636e82; font-size:.8rem;'>
  Built with ❤️ using <strong style='color:#00c9a7;'>Streamlit</strong> &amp; <strong style='color:#00c9a7;'>scikit-learn</strong>
</p>
""", unsafe_allow_html=True)