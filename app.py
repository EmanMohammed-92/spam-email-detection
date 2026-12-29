import streamlit as st
from model.predict import inference

st.set_page_config(page_title="Spam Email Detection", page_icon="📧")

# Airmail envelope look
st.markdown("""
<style>
.stApp, header[data-testid="stHeader"] {background:#E9EFF7;}
.stApp h1, .stApp p, .stApp label {color:#14284B;}
.stripe {height:12px; border-radius:6px; margin-bottom:8px;
  background:repeating-linear-gradient(135deg,#D64545 0 18px,#fff 18px 30px,#2456A6 30px 48px,#fff 48px 60px);}
.stTextInput input, .stTextArea textarea {background:#fff !important; color:#14284B !important;}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {color:#6B7A94 !important;}
.stButton button {width:100%; background:#2456A6; border:none;}
.stButton button:hover {background:#14284B;}
.stButton button p {color:#fff; font-weight:600;}
.result {padding:18px; border-radius:12px; background:#fff; border-left:10px solid; font-size:1.3rem; font-weight:700; color:#14284B;}
</style>
<div class="stripe"></div>
""", unsafe_allow_html=True)

st.title("📧 Spam Email Detection")
st.write("Paste an English email to check whether it looks like spam.")

subject = st.text_input("Subject (email metadata)", placeholder="e.g. Meeting on Monday")
body = st.text_area("Email text", height=200, placeholder="Paste the message here")

if st.button("Check email"):
    text = f"{subject} {body}"   # same format used in training
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        label, confidence = inference(text)
        if label is None:
            st.warning("This model supports English text only. Arabic is not supported.")
        else:
            color, message = ("#D64545", "🚫 Spam") if label == "Spam" else ("#2E8B57", "✅ Ham (not spam)")
            st.markdown(f'<div class="result" style="border-color:{color}">{message}</div>', unsafe_allow_html=True)
            st.progress(float(confidence), text=f"Confidence: {confidence:.1%}")
