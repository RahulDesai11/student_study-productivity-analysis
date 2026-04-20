import streamlit as st 
import pandas as pd 
from sklearn.linear_model import LinearRegression

st.set_page_config(
    page_title="What-If Analysis",
    page_icon="🔄",
    layout="wide"
)

# Header (fixed alignment)
st.markdown("<h2 style='text-align: center;'>🔄 What-If Simulation</h2>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar
st.sidebar.title("📊 AI Dashboard")
st.sidebar.markdown("### Navigate")
st.sidebar.markdown("🏠 Home")
st.sidebar.success("🔄 What-If Analysis")
st.sidebar.markdown("---")
st.sidebar.info("Use the sidebar to switch pages")

st.sidebar.title("📌 About Project")
st.sidebar.info("AI-based system to analyze and predict student productivity")

# Load Data (fix path issue)
df = pd.read_csv(r"C:\student_study&productivity analysis\study_log.csv")
df.columns = df.columns.str.lower().str.replace(" ", "_")

X = df[["study_hours", "sleep_hours", "screen_time"]]
y = df["productivity_score"]

model = LinearRegression()
model.fit(X, y)

# Title
st.subheader("🔄 Try improving your routine")
st.caption("Change your habits and instantly see how your productivity could improve")
st.write("👉 Adjust values to see how your productivity changes")

# Layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📥 Input Values")

    study = st.slider("📚 Study Hours", 0.0, 12.0, 4.0)
    st.caption("Recommended: 3–6 hrs")

    sleep = st.slider("😴 Sleep Hours", 0.0, 12.0, 6.0)
    st.caption("Recommended: 6–8 hrs")

    screen = st.slider("📱 Screen Time", 0.0, 12.0, 3.0)
    st.caption("Lower is better")

    analyze = st.button("🔍 Simulate Improvement")

# Suggestion Function
def give_suggestions(study, sleep, screen):
    suggestion = []
    
    if sleep < 6:
        suggestion.append("⚠️ You're sleeping less than recommended — this might be affecting your focus")
        
    if screen > 4:
        suggestion.append("📱 High Screen time detected - Stop Doomscrolling!")
        
    if study > 6:
        suggestion.append("📚 Slow down buddy,Overstudying reduce efficiency")
        
    if 6 <= sleep <= 8 and screen <= 4 and study >= 4:
        suggestion.append("✅ Your routine looks well balanced — keep it up!")
        
    return suggestion

with col2:
    st.markdown("### 📊 Productivity Comparison")

    if analyze:
        # Current baseline (you can adjust this logic later)
        current = model.predict([[4, 6, 3]])[0]

        # New prediction
        new = model.predict([[study, sleep, screen]])[0]

        improvement = new - current

        # Convert to percentage style (assuming scale ~0–10)
        current_percent = current * 10
        new_percent = new * 10

        st.metric("Current Productivity", f"{current_percent:.0f}%")
        st.metric("New Productivity", f"{new_percent:.0f}%", f"{improvement*10:+.0f}%")

        st.progress(min(new_percent / 100, 1.0))

        # Status
        if new >= 8:
            st.success("🟢 High Productivity")
        elif new >= 5:
            st.warning("🟡 Medium Productivity")
        else:
            st.error("🔴 Low Productivity")

        # Suggestions
        st.subheader("🤓 Smart Suggestions")
        suggestions = give_suggestions(study, sleep, screen)

        for s in suggestions:
            st.write(f"• {s}")

        st.markdown("---")

        # Show selected inputs
        colA, colB, colC = st.columns(3)
        colA.metric("📚 Study", study)
        colB.metric("😴 Sleep", sleep)
        colC.metric("📱 Screen", screen)

    else:
        st.info("👉 Adjust values and click 'Simulate Improvement'")