import streamlit as st
from model.predict import inference

st.set_page_config(page_title="Spam Email Detection", page_icon="📧")

# Blue and white theme
st.markdown("""
<style>
.stApp, header[data-testid="stHeader"] {background:#F3F8FF;}
.stApp p, .stApp label {color:#0B2A5B;}
.hero {background:linear-gradient(135deg,#0B3D91,#2F80ED); border-radius:18px;
  padding:28px 20px; text-align:center; margin-bottom:18px;}
.hero h1 {color:#fff; font-size:2rem; margin:0; padding:0;}
.stApp .hero p {color:#fff; margin:8px 0 0;}
.stTextInput input, .stTextArea textarea {background:#fff !important; color:#0B2A5B !important;}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {color:#6B7FA3 !important;}
div[data-baseweb="input"], div[data-baseweb="textarea"] {border:2px solid #B9D3FA; border-radius:10px; background:#fff;}
.stButton button {width:100%; background:#1656C0; border:none; border-radius:10px; padding:12px;}
.stButton button:hover {background:#0B3D91;}
.stButton button p {color:#fff; font-weight:600;}
.hero {position:relative; overflow:hidden;}
.fly {position:absolute; font-size:1.6rem; left:-40px; animation:fly 9s linear infinite; opacity:.7;}
@keyframes fly {to {left:110%; transform:translateY(-25px) rotate(12deg);}}
.stamp {display:inline-block; margin-top:8px; padding:8px 24px; border:4px double; border-radius:10px;
  font-size:1.8rem; transform:rotate(-6deg); animation:stamp .45s ease-out;}
@keyframes stamp {from {transform:scale(2.5) rotate(-6deg); opacity:0;}}
@media (prefers-reduced-motion:reduce) {.fly, .stamp {animation:none;}}
.result {padding:20px; border-radius:14px; background:#fff; border:2px solid;
  text-align:center; font-size:1.4rem; font-weight:700; color:#0B2A5B;}
</style>
<div class="hero"><span class="fly" style="top:12px">✉️</span><span class="fly" style="top:70px; animation-delay:4s">📨</span><h1>📧 Spam Email Detection</h1>
<p>Paste an English email to check whether it looks like spam.</p></div>
""", unsafe_allow_html=True)

def fill(subject_text, body_text):
    st.session_state.subject, st.session_state.body = subject_text, body_text

st.write("Try an example:")
left, right = st.columns(2)
left.button("🎁 Prize email", on_click=fill, args=("You won a free prize", "Congratulations! Click here to claim now"))
right.button("📅 Meeting email", on_click=fill, args=("Meeting", "Hi, can we move the meeting to Monday?"))

subject = st.text_input("Subject (email metadata)", key="subject", placeholder="e.g. Meeting on Monday")
body = st.text_area("Email text", key="body", height=200, placeholder="Paste the message here")

if st.button("Check email"):
    text = f"{subject} {body}"   # same format used in training
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        label, confidence = inference(text)
        if label is None:
            st.warning("This model supports English text only. Arabic is not supported.")
        else:
            color, message = ("#D64545", "🚫 SPAM") if label == "Spam" else ("#2E8B57", "✅ HAM")
            st.markdown(f'<div class="result" style="border-color:{color}"><div class="stamp" style="color:{color}">{message}</div></div>', unsafe_allow_html=True)
            st.progress(float(confidence), text=f"Confidence: {confidence:.1%}")
