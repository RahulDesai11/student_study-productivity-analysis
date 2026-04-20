import streamlit as st 
import pandas as pd 
import matplotlib.pyplot as pt 
import seaborn as sns
from sklearn.linear_model import LinearRegression

st.markdown("""
<style>
.card {
    background-color: rgba(255, 255, 255, 0.05);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 30px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
    <h1 style='text-align: center; color: #00C9A7;'>
        🚀 Student Productivity Analyzer
    </h1>
    <p style='text-align: center; font-size:17px;'>
        👨‍💻 Built by Rahul Desai
    </p>
    <p style='text-align: center; font-size:16px; color: #A0A0A0;'>
        Understand how your daily habits impact your focus and productivity
    </p>
""", unsafe_allow_html=True)

st.markdown("---")

st.sidebar.title("📊 AI Dashboard")

st.sidebar.markdown("### Navigate")
st.sidebar.success("🏠 Home")
st.sidebar.markdown("🔄 What-If Analysis")

st.sidebar.markdown("---")
st.sidebar.info("Use the sidebar to switch pages")

st.info("Go to 'What-If Analysis' from side bar to stimulate improvements ")

# Page Layout(Scaffold)
st.set_page_config(
    page_title= "Study Buddy(Productivity Analyzer)",
    page_icon= "📊",
    layout="wide"
)

st.markdown("""
            <style>.main{
                background-color : #0e1117;
                color: white;
            }
            h1, h2, h3{
                color:white;
            }
            </style>
            """,unsafe_allow_html=True)

#Data Loaded
df = pd.read_csv("C:\student_study&productivity analysis\study_log.csv")
df.columns = df.columns.str.lower().str.replace(" ","_")

#create productivity if not present
if "productivity_score" not in df.columns:
    df["productivity_score"]=(df["study_hours"]*2 + df["sleep_hours"])- df["screen_time"]

#Features & Target Data
X = df [["study_hours", "sleep_hours" , "screen_time"]]
y = df ["productivity_score"]

#Train model
model = LinearRegression()
model.fit(X, y)

#Suggestion Function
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

#Header
st.title("📚 Study Buddy (Productivity Analyzer)")
st.caption("Built to understand how daily habits affect my Productivity!")

st.markdown("---")

st.sidebar.title("📌 About Project")
st.sidebar.info("AI-based system to analyze and predict student productivity")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📥 Tell me about your daily routine")
    st.caption("Adjust the values below to see how your habits influence productivity")
    study = st.slider("Study Hours",0.0,12.0,4.0)
    st.caption("Recommended: 3–6 hrs/day")
    
    sleep = st.slider("Sleep Hours",0.0,12.0,6.0)
    st.caption("Recommended: 6–8 hrs/day")

    screen = st.slider("Screen Time (hrs)",0.0,10.0,3.0)
    st.caption("Lower is generally better")

    analyze = st.button("📝 Analyze Productivity")

with col2:

    st.markdown("### 📊 Your Productivity Score")
    st.caption("Based on your inputs, here's how productive your day might look")

    if analyze:
        prediction = model.predict([[study, sleep, screen]])
        score = prediction[0]

        # Convert to percentage (if your model is 0–10 scale)
        percent = score * 10  

        st.subheader(" Prediction Result")

        st.metric(
            "Predicted Productivity",
            f"{percent:.0f}%",
        )

        st.progress(percent / 100)

        # Status with proper colors
        if score >= 8:
            st.success(" You're on track for a highly productive day!")
        elif score >= 5:
            st.warning(" You're doing okay, but there's room to improve.")
        else:
            st.error(" Your current routine might be limiting your productivity.")

        # Suggestions
        st.subheader("🤓 Suggestions to improve your routine")
        st.caption("Small changes can make a big difference")
        suggestions = give_suggestions(study, sleep, screen)

        for s in suggestions:
            st.write(f"• {s}")

    else:
        st.info("👉 Enter your routine and click 'Analyze Productivity'")
        
    col1, col2, col3 = st.columns(3)

    col1.metric("📚 Study Hours", study)
    col2.metric("😴 Sleep Hours", sleep)
    col3.metric("📱 Screen Time", screen)

# Graphs Section

st.markdown("---")
st.markdown("## 📊 What the data suggests")
st.caption("These patterns are based on my data")

sns.set_style("darkgrid")

pt.rcParams.update({
    "axes.facecolor": "#0e1117",
    "figure.facecolor": "#0e1117",
    "axes.edgecolor": "white",
    "axes.labelcolor": "white",
    "xtick.color": "white",
    "ytick.color": "white",
    "text.color": "white"
})

col1, col2 = st.columns(2)

# Graph 1: Study vs Productivity
with col1:
    fig1, ax1 = pt.subplots()
    sns.scatterplot(x="study_hours", y="productivity_score", data=df, ax=ax1)
    sns.regplot(x="study_hours", y="productivity_score", data=df, scatter=False, ax=ax1)
    ax1.set_title("Study vs Productivity", fontsize=14, fontweight="bold")
    st.pyplot(fig1)

# Graph 2: Sleep vs Productivity
with col2:
    fig2, ax2 = pt.subplots()
    sns.scatterplot(x="sleep_hours", y="productivity_score", data=df, ax=ax2)
    sns.regplot(x="sleep_hours", y="productivity_score", data=df, scatter=False, ax=ax2)
    ax2.set_title("Sleep vs Productivity",fontsize=14, fontweight="bold")
    st.pyplot(fig2)

# Graph 3: Screen Time vs Productivity
fig3, ax3 = pt.subplots()
sns.scatterplot(x="screen_time", y="productivity_score", data=df, ax=ax3)
sns.regplot(x="screen_time", y="productivity_score", data=df, scatter=False, ax=ax3)
ax3.set_title("Screen Time vs Productivity",fontsize=14, fontweight="bold")
# st.pyplot(fig3)


st.markdown("### 📱 Screen Time Analysis")
st.pyplot(fig3)
st.caption("Note: Predictions are based on sample data and may not be 100% accurate")
