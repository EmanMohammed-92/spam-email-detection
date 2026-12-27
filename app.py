import streamlit as st
from model.predict import inference

st.title("📧 Spam Email Detection")
subject = st.text_input("Subject (email metadata)")
body = st.text_area("Email text", height=200)

if st.button("Check"):
    text = f"{subject} {body}"   # same format used in training
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        label, confidence = inference(text)
        if label is None:
            st.warning("This model supports English text only. Arabic is not supported.")
        else:
            (st.error if label == "Spam" else st.success)(f"{label} ({confidence:.1%} confidence)")
