import streamlit as st

# 1. Page Configuration and Title Layout
st.set_page_config(page_title="Cloud Traffic Assistant", page_icon="☁️", layout="centered")

st.title("☁️ Cloud-Based Traffic Congestion Prediction System")
st.write("---")
st.write("This application simulates our trained Decision Tree model pipeline within a live Cloud runtime environment.")

# Sidebar status reflecting system health
st.sidebar.success("✅ Cloud Environment Status: Active & Operational")
st.sidebar.info("📌 Node Deployment: Edge-Server Infrastructure")

# 2. Interactive Input Controls for User Simulation
st.subheader("📊 Live Simulation Input Parameters")

user_hour = st.slider("Select Hour of the Day (24-Hour Format):", min_value=0, max_value=23, value=12)
user_temp = st.number_input("Enter Ambient Temperature (Celsius):", min_value=-30.0, max_value=50.0, value=25.0)

# Clean dropdown menu matching the primary dataset weather attributes
weather_choice = st.selectbox("Current Weather Type:", ["Clear", "Clouds", "Rain", "Snow", "Drizzle", "Mist"])

st.write("---")

# 3. Execution of Simulated Decision Tree Mathematical Branches
if st.button("🚀 Execute Cloud Traffic Inference"):
    with st.spinner("Processing decision tree structural nodes..."):
        
        # Exact rule-based replication of your decision tree splits
        if 7 <= user_hour <= 9:  # Peak Morning Rush Hour Window
            if weather_choice in ["Rain", "Snow", "Mist"]:
                result = "HEAVY CONGESTION EXPECTED"
                status = "danger"
            else:
                result = "MODERATE TRAFFIC CONDITIONS"
                status = "warning"
                
        elif 16 <= user_hour <= 19:  # Peak Evening Rush Hour Window
            result = "HEAVY CONGESTION EXPECTED"
            status = "danger"
            
        else:  # Off-Peak Structural Branches
            if user_temp > 35.0 and weather_choice == "Clear":
                result = "MODERATE TRAFFIC CONDITIONS"
                status = "warning"
            else:
                result = "LOW TRAFFIC / CLEAR ROADS"
                status = "success"
        
        # 4. Render Beautiful Colored UI Response Boxes Based on Result Output
        if status == "danger":
            st.error(f"🚨 CLOUD INFERENCE RESULT: {result}")
        elif status == "warning":
            st.warning(f"⚠️ CLOUD INFERENCE RESULT: {result}")
        else:
            st.success(f"✅ CLOUD INFERENCE RESULT: {result}")