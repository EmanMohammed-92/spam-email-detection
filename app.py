import streamlit as st
from model.predict import inference

st.title("📧 Spam Email Detection")
text = st.text_area("Paste the email text here", height=200)

if st.button("Check"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        label, confidence = inference(text)
        if label is None:
            st.warning("This model supports English text only. Arabic is not supported.")
        else:
            (st.error if label == "Spam" else st.success)(f"{label} ({confidence:.1%} confidence)")
