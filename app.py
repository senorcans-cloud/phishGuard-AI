

import streamlit as st
from ai_detector import analyze_with_ai

st.set_page_config(
    page_title="PhishGuard AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ PhishGuard AI")
st.subheader("AI-powered phishing detector")

st.write(
    "Analyze suspicious emails using artificial intelligence."
)

st.info(
    "Use fictional emails only. Content is sent to Google Gemini."
)

email = st.text_area(
    "Enter the email to analyze",
    height=200,
    placeholder="Paste a suspicious email here..."
)

if st.button("Analyze email", type="primary"):

    if not email.strip():
        st.warning("Please enter an email.")

    else:

        try:

            with st.spinner("Gemini is analyzing your email..."):
                result = analyze_with_ai(email)

            score = result["risk_score"]
            level = result["risk_level"]

            st.divider()
            st.header("Analysis Results")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Risk Score", f"{score}/100")

            with col2:
                st.metric("Risk Level", level)

            st.progress(score)

            if score > 70:
                st.error("🔴 HIGH RISK — Potential phishing")

            elif score > 30:
                st.warning("🟠 MEDIUM RISK — Exercise caution")

            else:
                st.success("🟢 LOW RISK — Few detected indicators")

            st.subheader("Threat Indicators")

            if result["indicators"]:

                for indicator in result["indicators"]:
                    st.write("⚠️", indicator)

            else:
                st.write("No obvious threat indicators detected.")

            st.subheader("AI Explanation")
            st.write(result["explanation"])

            with st.expander("View raw JSON response"):
                st.json(result)

        except (RuntimeError, ValueError) as error:
            st.error(f"Analysis failed: {error}")

st.divider()

st.caption(
    "Powered by Google Gemini | AI analysis is not a guarantee of email safety."
)
