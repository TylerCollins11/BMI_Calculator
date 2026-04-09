import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# --- Custom CSS ---
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .main {
            background-color: #0f0f0f;
        }

        .block-container {
            padding-top: 3rem;
            padding-bottom: 3rem;
            max-width: 600px;
        }

        h1 {
            font-family: 'Syne', sans-serif !important;
            font-weight: 800 !important;
            font-size: 3rem !important;
            color: #f0f0f0 !important;
            letter-spacing: -1px;
        }

        .subtitle {
            color: #888;
            font-size: 1rem;
            margin-top: -1rem;
            margin-bottom: 2rem;
        }

        .stSlider > div > div > div > div {
            background-color: #c8f135 !important;
        }

        .result-card {
            background: linear-gradient(135deg, #1a1a1a, #222);
            border: 1px solid #333;
            border-radius: 16px;
            padding: 2rem;
            margin-top: 2rem;
            text-align: center;
        }

        .bmi-value {
            font-family: 'Syne', sans-serif;
            font-size: 4.5rem;
            font-weight: 800;
            line-height: 1;
        }

        .bmi-label {
            font-size: 1.25rem;
            font-weight: 500;
            margin-top: 0.5rem;
        }

        .bmi-desc {
            color: #888;
            font-size: 0.9rem;
            margin-top: 1rem;
        }

        .category-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 8px;
            margin-top: 2rem;
        }

        .cat-item {
            background: #1a1a1a;
            border: 1px solid #2a2a2a;
            border-radius: 10px;
            padding: 0.6rem;
            text-align: center;
            font-size: 0.75rem;
        }

        .cat-dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            margin: 0 auto 4px auto;
        }

        .stButton > button {
            width: 100%;
            background-color: #c8f135 !important;
            color: #0f0f0f !important;
            border: none !important;
            border-radius: 12px !important;
            font-family: 'Syne', sans-serif !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
            padding: 0.75rem !important;
            transition: opacity 0.2s;
        }

        .stButton > button:hover {
            opacity: 0.85 !important;
        }
    </style>
""", unsafe_allow_html=True)


# --- Header ---
st.markdown("<h1>⚖️ BMI Calculator</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">Body Mass Index · Weight (kg) / Height² (m)</p>', unsafe_allow_html=True)

# --- Inputs ---
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        max_value=300.0,
        value=70.0,
        step=0.5,
        format="%.1f"
    )

with col2:
    height = st.number_input(
        "Height (m)",
        min_value=0.5,
        max_value=2.5,
        value=1.75,
        step=0.01,
        format="%.2f"
    )

st.markdown("<br>", unsafe_allow_html=True)
calculate = st.button("Calculate BMI")

# --- BMI Logic ---
def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "#60a5fa", "Below 18.5"
    elif bmi < 25.0:
        return "Normal Weight", "#c8f135", "18.5 – 24.9"
    elif bmi < 30.0:
        return "Overweight", "#fb923c", "25.0 – 29.9"
    else:
        return "Obese", "#f87171", "30.0 and above"

# --- Result ---
if calculate:
    if height <= 0:
        st.error("Height must be greater than 0.")
    else:
        bmi = weight / (height ** 2)
        category, color, bmi_range = get_bmi_category(bmi)

        st.markdown(f"""
            <div class="result-card">
                <div class="bmi-value" style="color:{color};">{bmi:.1f}</div>
                <div class="bmi-label" style="color:{color};">{category}</div>
                <div class="bmi-desc">BMI Range: {bmi_range}</div>
            </div>
        """, unsafe_allow_html=True)

        # Category reference grid
        st.markdown("""
            <div class="category-grid">
                <div class="cat-item">
                    <div class="cat-dot" style="background:#60a5fa;"></div>
                    <div style="color:#60a5fa; font-weight:600;">Underweight</div>
                    <div style="color:#666;">Below 18.5</div>
                </div>
                <div class="cat-item">
                    <div class="cat-dot" style="background:#c8f135;"></div>
                    <div style="color:#c8f135; font-weight:600;">Normal</div>
                    <div style="color:#666;">18.5 – 24.9</div>
                </div>
                <div class="cat-item">
                    <div class="cat-dot" style="background:#fb923c;"></div>
                    <div style="color:#fb923c; font-weight:600;">Overweight</div>
                    <div style="color:#666;">25.0 – 29.9</div>
                </div>
                <div class="cat-item">
                    <div class="cat-dot" style="background:#f87171;"></div>
                    <div style="color:#f87171; font-weight:600;">Obese</div>
                    <div style="color:#666;">30.0+</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.info("ℹ️ BMI is a screening tool, not a diagnostic measure. Consult a healthcare provider for a full health assessment.")
