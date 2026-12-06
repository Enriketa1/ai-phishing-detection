from pathlib import Path
import joblib
import streamlit as st

st.title("Phishing email detection — research prototype")
st.caption("Local demonstration only. Predictions are not a security verdict. Do not enter confidential email.")
path = Path("results/logistic.joblib")
if not path.exists():
    st.info("Train the model using src/evaluate.py first.")
    st.stop()
model = joblib.load(path)  # Load only your own locally trained artifact.
email = st.text_area("Email text")
if st.button("Analyze") and email.strip():
    text = " ".join(email.lower().split())
    score = float(model.predict_proba([text])[0, 1])
    st.metric("Model phishing score", f"{score:.1%}")
    st.write("Predicted phishing" if model.predict([text])[0] == 1 else "Predicted legitimate")
    st.caption("Score is not a calibrated probability of real-world risk.")
