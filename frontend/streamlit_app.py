import httpx
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Purchase Predictor", page_icon="🛒")
st.title("Online Shopper Purchase Predictor")
st.write("Enter details about a browsing session to predict whether it will end in a purchase.")

try:
    response = httpx.get(f"{API_URL}/health", timeout=2)
    response.raise_for_status()
    st.success("Connected to the prediction API.")
except httpx.HTTPError:
    st.error("Can't reach the API. Start it first with: python -m uvicorn app.main:app --reload")
    st.stop()
