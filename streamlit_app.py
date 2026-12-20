
import streamlit as st

st.set_page_config(
    page_title="AI-Powered Intelligent Transport System",
    page_icon="🚌",
    layout="wide"
)

st.title("🚌 AI-Powered Intelligent Transport System")
st.subheader("Passenger Demand Forecasting & Smart Capacity Allocation")

st.info(
    "Historical CyRide transport analytics demonstration. "
    "The results are based on data from Ames, Iowa (2021–2023), "
    "not live Pakistani transport data."
)

st.markdown("---")

st.header("Project Modules")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Crowding Risk Prediction")
    st.write("Identify historical high-crowding risk patterns.")

with col2:
    st.subheader("Passenger Demand Forecasting")
    st.write("Explore historical passenger boarding patterns.")

st.markdown("---")
st.success("Streamlit application started successfully!")
