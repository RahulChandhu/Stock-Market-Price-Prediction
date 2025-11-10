import streamlit as st
from prediction_helper import predict_stock_price

# --- Page Config ---
st.set_page_config(
    page_title="📈 Stock Market Price Predictor",
    page_icon="💹",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Dark Theme + Center Alignment ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: white;
    }
    h1, h2, h3 {
        text-align: center;
        color: #00ffcc;
    }
    .stSlider > div[data-testid="stSlider"] > div > div {
        background-color: #00cc99 !important;
    }
    .stButton button {
        background-color: #00cc99;
        color: white;
        border-radius: 10px;
        font-weight: bold;
    }
    .stButton button:hover {
        background-color: #00ffaa;
        color: black;
    }
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.markdown("<h1>💹 Stock Market Price Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px;'>Enter the stock indicators below to predict its <b>closing price</b>.</p>", unsafe_allow_html=True)

# --- Sliders for Input ---
st.subheader("📊 Enter Stock Details")

col1, col2 = st.columns(2)

with col1:
    open_price = st.slider("Open Price", 0.0, 5000.0, 1000.0, step=10.0)
    low_price = st.slider("Low Price", 0.0, 5000.0, 900.0, step=10.0)
    ma7 = st.slider("MA7 (7-day Avg)", 0.0, 5000.0, 950.0, step=10.0)

with col2:
    high_price = st.slider("High Price", 0.0, 5000.0, 1100.0, step=10.0)
    volume = st.slider("Volume", 0.0, 1_000_000.0, 50000.0, step=5000.0)
    ma30 = st.slider("MA30 (30-day Avg)", 0.0, 5000.0, 970.0, step=10.0)

# --- Predict Button ---
if st.button("🚀 Predict Closing Price"):
    predicted_price = predict_stock_price(open_price, high_price, low_price, volume, ma7, ma30)
    st.success(f"💰 **Predicted Closing Price:** ${predicted_price:,.2f}")
    st.balloons()

# --- Footer ---
st.markdown("---")
st.markdown("<p style='text-align:center;'>Made with ❤️ by <b>SR Rahul</b> | Data Science Project</p>", unsafe_allow_html=True)
