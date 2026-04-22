import streamlit as st
import tempfile
import time
import plotly.graph_objects as go
import plotly.express as px

from modules.web_defacement import WebDefacementDetector
from modules.vulnerability_scanner import VulnerabilityScanner
from modules.apk_scanner import APKScanner
from modules.ai_engine import analyze_security

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="GuardianEye", layout="wide")

# ---------------- UI CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    font-family: 'Poppins', sans-serif;
    color: white;
}

/* Title */
h1 {
    text-align: center;
    font-size: 45px;
    font-weight: 700;
    background: -webkit-linear-gradient(#00c6ff, #0072ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Card */
.card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border-radius: 15px;
    padding: 25px;
    margin: 20px auto;
    max-width: 900px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    animation: fadeIn 0.8s ease-in;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(135deg, #00c6ff, #0072ff);
    color: white;
    border-radius: 25px;
    padding: 10px 25px;
    font-weight: bold;
    border: none;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 10px #00c6ff;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.6);
}

/* Animation */
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div style="text-align:center;">
    <h1>🛡️ Sentinel-X</h1>
    <p style="color:#bbb;">AI Powered Web & Mobile Security Dashboard</p>
</div>
""", unsafe_allow_html=True)

# ---------------- FUNCTIONS ----------------
def show_gauge(value, title):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title},
        gauge={
            'axis': {'range': [0,100]},
            'bar': {'color': "red"},
            'steps': [
                {'range': [0,30], 'color': "green"},
                {'range': [30,70], 'color': "orange"},
                {'range': [70,100], 'color': "red"}
            ]
        }
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={'color': "white"}
    )

    st.plotly_chart(fig, use_container_width=True)


wd = WebDefacementDetector()
vs = VulnerabilityScanner()
apk = APKScanner()

menu = st.sidebar.selectbox("Select Module", [
    "Web Defacement",
    "Vulnerability Scanner",
    "APK Scanner"
])


if menu == "Web Defacement":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    url = st.text_input("Enter Website URL")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📸 Set Baseline"):
            with st.spinner("Capturing baseline..."):
                wd.set_baseline(url)
            st.success("Baseline Saved")

    with col2:
        if st.button("🔍 Scan Website"):
            try:
                progress = st.progress(0)
                for i in range(100):
                    time.sleep(0.01)
                    progress.progress(i+1)

                score, change = wd.detect(url)

                c1, c2 = st.columns(2)

                with c1:
                    show_gauge(change, "Defacement Risk")

                with c2:
                    st.metric("Similarity Score", f"{score:.2f}")

                if change > 20:
                    st.error("⚠️ High Risk Detected")
                else:
                    st.success("✅ Website Safe")

                ai = analyze_security({}, {"change": change})
                st.markdown("### 🤖 AI Analysis")
                st.info(ai)

            except Exception as e:
                st.error(e)

    st.markdown('</div>', unsafe_allow_html=True)

elif menu == "Vulnerability Scanner":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    url = st.text_input("Enter Website URL")

    if st.button("🔍 Scan"):
        with st.spinner("Scanning vulnerabilities..."):
            result = vs.scan(url)

        st.write(result)

        if result["missing_headers"]:
            fig = px.bar(
                x=result["missing_headers"],
                y=[1]*len(result["missing_headers"]),
                title="Missing Security Headers"
            )
            st.plotly_chart(fig)

        ai = analyze_security(result, {})
        st.markdown("### 🤖 AI Analysis")
        st.info(ai)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- APK SCANNER ----------------
elif menu == "APK Scanner":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    file = st.file_uploader("Upload APK", type=["apk"])

    if file:
        with st.spinner("Analyzing APK..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".apk") as f:
                f.write(file.read())
                path = f.name

            result = apk.analyze(path)

        show_gauge(result["risk_score"], "APK Risk Score")

        if result["dangerous_permissions"]:
            fig = px.bar(
                x=result["dangerous_permissions"],
                y=[1]*len(result["dangerous_permissions"]),
                title="Dangerous Permissions"
            )
            st.plotly_chart(fig)

        ai = analyze_security({}, {}, result)
        st.markdown("### 🤖 AI Analysis")
        st.info(ai)

    st.markdown('</div>', unsafe_allow_html=True)