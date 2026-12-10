import os

import httpx
import streamlit as st

API_URL = os.environ.get("API_URL", "http://127.0.0.1:8000")

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
VISITOR_TYPES = ["New_Visitor", "Returning_Visitor", "Other"]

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

with st.form("session_form"):
    st.subheader("Pages visited")
    col1, col2 = st.columns(2)
    administrative = col1.number_input("Administrative pages", min_value=0, value=2)
    administrative_duration = col2.number_input(
        "Time on administrative pages (s)", min_value=0.0, value=80.0
    )
    informational = col1.number_input("Informational pages", min_value=0, value=0)
    informational_duration = col2.number_input(
        "Time on informational pages (s)", min_value=0.0, value=0.0
    )
    product_related = col1.number_input("Product pages", min_value=0, value=35)
    product_related_duration = col2.number_input(
        "Time on product pages (s)", min_value=0.0, value=1200.5
    )

    st.subheader("Session behaviour")
    col1, col2 = st.columns(2)
    bounce_rates = col1.number_input(
        "Bounce rate", min_value=0.0, max_value=1.0, value=0.0, step=0.001, format="%.3f"
    )
    exit_rates = col2.number_input(
        "Exit rate", min_value=0.0, max_value=1.0, value=0.015, step=0.001, format="%.3f"
    )
    page_values = col1.number_input("Page value", min_value=0.0, value=25.0)
    special_day = col2.select_slider(
        "Closeness to a special day", options=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0], value=0.0
    )

    st.subheader("Visit details")
    col1, col2 = st.columns(2)
    month = col1.selectbox("Month", MONTHS, index=MONTHS.index("Nov"))
    visitor_type = col2.selectbox("Visitor type", VISITOR_TYPES)
    weekend = st.checkbox("Weekend")

    st.subheader("Technical details")
    col1, col2, col3, col4 = st.columns(4)
    operating_system = col1.number_input("Operating system", min_value=1, value=2)
    browser = col2.number_input("Browser", min_value=1, value=2)
    region = col3.number_input("Region", min_value=1, value=1)
    traffic_type = col4.number_input("Traffic type", min_value=1, value=2)

    submitted = st.form_submit_button("Predict")

if submitted:
    session = {
        "Administrative": administrative,
        "Administrative_Duration": administrative_duration,
        "Informational": informational,
        "Informational_Duration": informational_duration,
        "ProductRelated": product_related,
        "ProductRelated_Duration": product_related_duration,
        "BounceRates": bounce_rates,
        "ExitRates": exit_rates,
        "PageValues": page_values,
        "SpecialDay": special_day,
        "Month": month,
        "OperatingSystems": operating_system,
        "Browser": browser,
        "Region": region,
        "TrafficType": traffic_type,
        "VisitorType": visitor_type,
        "Weekend": weekend,
    }

    try:
        response = httpx.post(f"{API_URL}/predict", json=session, timeout=5)
        response.raise_for_status()
    except httpx.HTTPError as error:
        st.error(f"Prediction failed: {error}")
        st.stop()

    result = response.json()
    probability = result["probability"]

    st.subheader("Prediction")
    st.metric("Purchase probability", f"{probability:.0%}")
    st.progress(probability)

    if result["will_purchase"]:
        st.success("This session is likely to end in a purchase.")
    else:
        st.warning("This session is unlikely to end in a purchase.")

    with st.expander("Data sent to the API"):
        st.json(session)
