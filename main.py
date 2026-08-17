import streamlit as st
import pickle
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #050816, #111827, #1e1b4b);
}

.block-container {
    max-width: 900px;
    padding-top: 50px;
}

h1 {
    text-align: center;
    font-size: 55px !important;
    font-weight: 800 !important;
    color: white !important;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #a5b4fc;
    font-size: 18px;
    margin-bottom: 35px;
}

.card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 25px;
    padding: 30px;
    box-shadow: 0 20px 50px rgba(0,0,0,0.35);
}

.stTextArea textarea {
    background-color: rgba(255,255,255,0.08) !important;
    color: white !important;
    border-radius: 15px !important;
    font-size: 16px !important;
}

.stButton button {
    width: 100%;
    border-radius: 15px;
    height: 55px;
    font-size: 18px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("model.pkl", "rb"))

st.title("🛡️ EMAIL/SMS SHIELD")

st.markdown(
    '<div class="subtitle">AI Powered SMS Spam Detection System</div>',
    unsafe_allow_html=True
)
st.write("AI Powered SMS Spam Detection")

message = st.text_area(
    "📩 Enter your SMS",
    placeholder="Type your message here...",
    height=150
)

check = st.button("🚀 ANALYZE MESSAGE", use_container_width=True)

if check:

    if message.strip() == "":
        st.warning("⚠️ Please enter a message.")

    else:
        transformed = vectorizer.transform([message])
        prediction = model.predict(transformed)[0]

        if prediction == 1:
            st.error("🚨 SPAM MESSAGE DETECTED")
            st.write("This message looks suspicious or unwanted.")

        else:
            st.success("✅ HAM / NORMAL MESSAGE")
            st.write("This message looks safe.")