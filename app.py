
# IPL Winning Team Prediction - Streamlit App
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="IPL Winning Team Prediction", page_icon="🏏", layout="wide")

st.markdown("""
<style>
.main-title{font-size:40px;font-weight:bold;color:#f4c430;}
.footer{text-align:center;color:gray;font-size:14px;}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    return joblib.load("Models/final_pipeline.pkl")

pipeline = load_model()

teams = sorted([
"Chennai Super Kings","Deccan Chargers","Delhi Capitals","Delhi Daredevils",
"Gujarat Lions","Kings XI Punjab","Kochi Tuskers Kerala",
"Kolkata Knight Riders","Mumbai Indians","Pune Warriors",
"Rajasthan Royals","Rising Pune Supergiant","Rising Pune Supergiants",
"Royal Challengers Bangalore","Sunrisers Hyderabad"
])

cities = sorted([
"Ahmedabad","Bangalore","Bengaluru","Bloemfontein","Cape Town","Centurion",
"Chandigarh","Chennai","Cuttack","Delhi","Dharamsala","Durban",
"East London","Hyderabad","Indore","Jaipur","Johannesburg","Kanpur",
"Kimberley","Kochi","Kolkata","Mohali","Mumbai","Nagpur",
"Port Elizabeth","Pune","Raipur","Rajkot","Ranchi","Sharjah",
"Unknown","Visakhapatnam"
])

with st.sidebar:
    st.title("📌 About")
    st.write("""
**Model:** Logistic Regression

**Project:** IPL Winning Team Prediction

Predicts the probability of the chasing team winning.
""")

st.markdown('<div class="main-title">🏏 IPL Winning Team Prediction</div>', unsafe_allow_html=True)
st.write("Enter the live match situation below.")

c1,c2=st.columns(2)

with c1:
    batting_team=st.selectbox("Batting Team",teams,index=0)
    city=st.selectbox("City",cities)
    target=st.number_input("Target",1,300,180)
    current_score=st.number_input("Current Score",0,300,100)

with c2:
    bowling_team=st.selectbox("Bowling Team",teams,index=1)
    runs_left=st.number_input("Runs Left",0,300,80)
    balls_left=st.number_input("Balls Left",1,120,60)
    wickets_remaining=st.slider("Wickets Remaining",0,10,7)

balls_bowled=120-balls_left
current_rr=0 if balls_bowled==0 else current_score*6/balls_bowled
required_rr=runs_left*6/balls_left

st.divider()
m1,m2,m3,m4=st.columns(4)
m1.metric("Target",target)
m2.metric("Score",current_score)
m3.metric("Current RR",f"{current_rr:.2f}")
m4.metric("Required RR",f"{required_rr:.2f}")

if st.button("🚀 Predict Winning Probability",use_container_width=True):

    if batting_team==bowling_team:
        st.error("Batting and Bowling teams must be different.")
        st.stop()

    if current_score>target:
        st.error("Current score cannot exceed target.")
        st.stop()

    sample=pd.DataFrame({
        "batting_team":[batting_team],
        "bowling_team":[bowling_team],
        "city":[city],
        "target":[target],
        "current_score":[current_score],
        "runs_left":[runs_left],
        "balls_left":[balls_left],
        "wickets_remaining":[wickets_remaining],
        "current_run_rate":[current_rr],
        "required_run_rate":[required_rr]
    })

    probs=pipeline.predict_proba(sample)[0]
    lose,win=probs

    st.success("Prediction Complete!")

    a,b=st.columns(2)
    with a:
        st.metric(f"🏏 {batting_team}",f"{win*100:.2f}%")
        st.progress(float(win))
    with b:
        st.metric(f"🏏 {bowling_team}",f"{lose*100:.2f}%")
        st.progress(float(lose))

st.divider()
st.markdown("<div class='footer'>Developed by <b>Saurabh Jain</b><br>Machine Learning Internship Project</div>", unsafe_allow_html=True)
