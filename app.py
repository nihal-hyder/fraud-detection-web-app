import streamlit as st
import pandas as pd
import joblib

# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Bank Deposit AI",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# Custom CSS
# ---------------------------------------------------------
st.markdown(
    """
    <style>
        /* ===== DARK BANKING THEME ===== */
        .stApp {
            background:
                radial-gradient(circle at 8% 5%, rgba(239, 68, 68, .16), transparent 26%),
                radial-gradient(circle at 92% 10%, rgba(220, 38, 38, .11), transparent 25%),
                radial-gradient(circle at 50% 100%, rgba(127, 29, 29, .10), transparent 35%),
                #07090d;
            color: #f8fafc;
        }

        .main .block-container {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        /* Main Streamlit text */
        .stApp p, .stApp label, .stApp span, .stApp div {
            color: #e5e7eb;
        }

        /* Hero */
        .hero {
            padding: 2.2rem 2.4rem;
            border-radius: 26px;
            background:
                radial-gradient(circle at 85% 15%, rgba(248,113,113,.25), transparent 25%),
                linear-gradient(135deg, #16090b 0%, #3b0d12 48%, #111827 100%);
            border: 1px solid rgba(248,113,113,.28);
            color: white;
            box-shadow: 0 20px 55px rgba(0,0,0,.45), 0 0 40px rgba(220,38,38,.08);
            margin-bottom: 1.5rem;
        }

        .hero h1 {
            color: #fff !important;
            font-size: 2.4rem;
            margin-bottom: .35rem;
            text-shadow: 0 0 24px rgba(248,113,113,.18);
        }

        .hero p {
            color: #fecaca !important;
            font-size: 1.05rem;
            margin: 0;
        }

        /* Section cards */
        .section-card {
            background: linear-gradient(145deg, rgba(20,24,32,.96), rgba(13,16,22,.96));
            border: 1px solid #292f3a;
            border-radius: 20px;
            padding: 1.15rem 1.35rem .7rem;
            margin-bottom: 1.2rem;
            box-shadow: 0 12px 32px rgba(0,0,0,.25);
        }

        .section-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #f8fafc !important;
            margin-bottom: .6rem;
        }

        /* Inputs */
        .stTextInput input, .stNumberInput input,
        div[data-baseweb="select"] > div {
            background-color: #0b0f15 !important;
            color: #f8fafc !important;
            border-color: #303743 !important;
        }

        input {
            color: #f8fafc !important;
        }

        /* Selectbox dropdown */
        div[data-baseweb="popover"],
        div[data-baseweb="menu"],
        ul[role="listbox"] {
            background-color: #11151d !important;
        }

        li[role="option"] {
            color: #f8fafc !important;
        }

        li[role="option"]:hover {
            background-color: #3f1117 !important;
        }

        /* Metric cards */
        .metric-card {
            background: linear-gradient(145deg, #151a22, #0d1117);
            border: 1px solid #2b323e;
            border-radius: 18px;
            padding: 1rem;
            text-align: center;
            box-shadow: 0 10px 25px rgba(0,0,0,.25);
        }

        .metric-label {
            color: #94a3b8 !important;
            font-size: .85rem;
        }

        .metric-value {
            color: #f8fafc !important;
            font-size: 1.45rem;
            font-weight: 750;
        }

        /* Red AI button */
        div.stButton > button {
            width: 100%;
            border-radius: 14px;
            min-height: 3.15rem;
            font-weight: 800;
            border: 1px solid #ef4444;
            background: linear-gradient(135deg, #991b1b, #dc2626, #7f1d1d);
            color: white !important;
            box-shadow: 0 10px 30px rgba(220,38,38,.25);
            transition: all .2s ease;
        }

        div.stButton > button:hover {
            transform: translateY(-2px);
            border-color: #f87171;
            box-shadow: 0 14px 35px rgba(239,68,68,.38);
        }

        /* Result */
        .result-box {
            border-radius: 20px;
            padding: 1.3rem 1.5rem;
            margin-top: 1rem;
            border: 1px solid #3b3034;
            background: linear-gradient(145deg, #17151a, #0e1015);
            box-shadow: 0 12px 30px rgba(0,0,0,.28);
        }

        .result-title {
            color: #fff !important;
            font-size: 1.45rem;
            font-weight: 800;
            margin-bottom: .3rem;
        }

        .result-text {
            color: #cbd5e1 !important;
            margin-bottom: 0;
        }

        /* Streamlit metric */
        [data-testid="stMetric"] {
            background: #11151d;
            border: 1px solid #303743;
            padding: 12px;
            border-radius: 14px;
        }

        [data-testid="stMetricLabel"] {
            color: #94a3b8 !important;
        }

        [data-testid="stMetricValue"] {
            color: #f8fafc !important;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background:
                radial-gradient(circle at 50% 5%, rgba(220,38,38,.16), transparent 28%),
                #090b10;
            border-right: 1px solid #252a33;
        }

        [data-testid="stSidebar"] * {
            color: #e5e7eb;
        }

        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #f8fafc !important;
        }

        /* Divider */
        hr {
            border-color: #2b3038 !important;
        }

        /* Footer */
        .footer {
            text-align: center;
            color: #64748b !important;
            font-size: .82rem;
            margin-top: 2rem;
        }

        /* Make Streamlit alerts readable */
        [data-testid="stAlert"] {
            border-radius: 14px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Load model
# ---------------------------------------------------------
@st.cache_resource
def load_model():
    return joblib.load("bank_svc_model.pkl")

pipeline = load_model()

# ---------------------------------------------------------
# Hero
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>🏦 Bank Deposit AI</h1>
        <p>Predict whether a customer is likely to subscribe to a term deposit using machine learning.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## 🧠 AI Bank Predictor")
    st.write("Enter the customer's profile and campaign history.")
    st.write("Build By Nihal Hyder.")

    st.divider()

    st.markdown("### How it works")
    st.write("1. Enter customer information")
    st.write("2. AI processes the features")
    st.write("3. SVC classifier predicts the outcome")

    st.divider()
    st.caption("Model: Support Vector Classifier (SVC)")
    st.caption("Preprocessing: One-Hot Encoding + Scaling")

# ---------------------------------------------------------
# Customer profile
# ---------------------------------------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">👤 Customer Profile</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", min_value=18, max_value=100, value=35)
    marital = st.selectbox(
        "Marital Status",
        ["married", "single", "divorced"]
    )

with col2:
    job = st.selectbox(
        "Job Type",
        [
            "blue-collar", "management", "technician", "admin.",
            "services", "retired", "self-employed", "entrepreneur",
            "unemployed", "housemaid", "student", "unknown"
        ]
    )
    education = st.selectbox(
        "Education Level",
        ["secondary", "tertiary", "primary", "unknown"]
    )

with col3:
    balance = st.number_input(
        "Average Annual Balance ($)",
        value=1000,
        step=100
    )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Financial profile
# ---------------------------------------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">💳 Financial Profile</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    default = st.selectbox("Credit in Default?", ["no", "yes"])

with col2:
    housing = st.selectbox("Housing Loan?", ["no", "yes"])

with col3:
    loan = st.selectbox("Personal Loan?", ["no", "yes"])

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Campaign information
# ---------------------------------------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">📞 Campaign & Contact History</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    contact = st.selectbox(
        "Contact Method",
        ["cellular", "telephone", "unknown"]
    )

with col2:
    month = st.selectbox(
        "Last Contact Month",
        ["jan", "feb", "mar", "apr", "may", "jun",
         "jul", "aug", "sep", "oct", "nov", "dec"]
    )

with col3:
    day = st.number_input(
        "Last Contact Day",
        min_value=1,
        max_value=31,
        value=15
    )

with col4:
    campaign = st.number_input(
        "Current Campaign Contacts",
        min_value=1,
        value=1
    )

col5, col6 = st.columns(2)

with col5:
    pdays = st.number_input(
        "Days Since Previous Campaign (-1 = none)",
        value=-1
    )

with col6:
    previous = st.number_input(
        "Previous Contacts",
        min_value=0,
        value=0
    )

poutcome = st.selectbox(
    "Previous Campaign Outcome",
    ["unknown", "failure", "other", "success"]
)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Quick summary
# ---------------------------------------------------------
st.markdown("### 📌 Customer Snapshot")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Age</div>'
        f'<div class="metric-value">{age}</div></div>',
        unsafe_allow_html=True
    )

with m2:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Balance</div>'
        f'<div class="metric-value">${balance:,.0f}</div></div>',
        unsafe_allow_html=True
    )

with m3:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Campaign Contacts</div>'
        f'<div class="metric-value">{campaign}</div></div>',
        unsafe_allow_html=True
    )

with m4:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Previous Contacts</div>'
        f'<div class="metric-value">{previous}</div></div>',
        unsafe_allow_html=True
    )

st.write("")

# ---------------------------------------------------------
# Prediction
# ---------------------------------------------------------
if st.button("🔮 Analyze Customer", type="primary"):
    input_data = pd.DataFrame([{
        "age": age,
        "job": job,
        "marital": marital,
        "education": education,
        "default": default,
        "balance": balance,
        "housing": housing,
        "loan": loan,
        "contact": contact,
        "day": day,
        "month": month,
        "campaign": campaign,
        "pdays": pdays,
        "previous": previous,
        "poutcome": poutcome
    }])

    with st.spinner("🤖 AI is analyzing the customer profile..."):
        prediction = pipeline.predict(input_data)[0]

    st.markdown("---")

    if prediction == "yes":
        st.markdown(
            """
            <div class="result-box">
                <div class="result-title">🎉 High-Intent Customer</div>
                <p class="result-text">
                    The model predicts that this customer is likely to subscribe
                    to the term deposit. Consider prioritizing this customer for
                    follow-up.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.balloons()
        st.success("Prediction: YES")



    else:
        st.markdown(
            """
            <div class="result-box">
                <div class="result-title">📉 Low-Intent Customer</div>
                <p class="result-text">
                    The model predicts that this customer is unlikely to subscribe.
                    Consider using lower-cost or less frequent outreach.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.error("Prediction: NO")

    

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        🏦 Bank Deposit AI • Machine Learning Classification Demo<br>
        Predictions are model estimates and should support—not replace—business decisions.
    </div>
    """,
    unsafe_allow_html=True,
)
