import streamlit as st
import random
from datetime import datetime

st.set_page_config(layout="wide", page_title="Mine Fleet Dashboard", page_icon="⛏️")

st.title("⛏️ MINING FLEET DASHBOARD - CONTINUOUS OPERATIONS")
st.caption(f"Live: {datetime.now().strftime('%H:%M:%S')} | Loading → Hauling → Crusher")

# Cycle
sec = datetime.now().second % 9
stage = 0 if sec < 3 else 1 if sec < 6 else 2
names = ["LOADING", "HAULING", "CRUSHER"]

# Top metrics - ORIGINAL
c1, c2, c3, c4 = st.columns(4)
c1.metric("CURRENT STAGE", names[stage], f"{stage+1}/3")
c2.metric("🚛 Dumpers Active", "8", "+2")
c3.metric("⛏️ Excavator Load", "142 TPH", "+12%")
c4.metric("🏭 Crusher Output", "128 TPH", "-3%")

# Animated haul road - ORIGINAL ANIMATION
st.markdown("""
<style>
.haul-road { background: linear-gradient(to bottom, #FF6B35 0%, #FF8E53 18%, #FE6B8B 38%, #8E2DE2 68%, #4A00E0 100%); height: 280px; position: relative; overflow: hidden; border-radius: 15px; margin: 15px 0; }
.road { position: absolute; bottom: 0; width: 100%; height: 70px; background: #5D2E0F; border-top: 5px dashed #FFD700; }
.dumper { position: absolute; bottom: 25px; font-size: 65px; animation: move 7s linear infinite; }
@keyframes move { 0%{left:-120px} 100%{left:110%} }
.excav { position: absolute; bottom: 25px; left: 46%; font-size: 75px; }
.arm { position: absolute; bottom: 65px; left: 53%; font-size: 55px; animation: dig 2s ease-in-out infinite; transform-origin: left; }
@keyframes dig { 0%,100%{transform:rotate(0deg)} 50%{transform:rotate(-30deg)} }
.stage-active { border: 3px solid #00FF00; box-shadow: 0 0 20px #00FF00; border-radius: 10px; padding: 5px; }
.stage-inactive { opacity: 0.5; border-radius: 10px; padding: 5px; }
</style>
<div class="haul-road">
    <div class="road"></div>
    <div class="dumper">🚚</div>
    <div class="excav">🚜</div>
    <div class="arm">🦾</div>
</div>
""", unsafe_allow_html=True)

# 3 Stages - ORIGINAL
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="{"stage-active" if stage==0 else "stage-inactive"}">', unsafe_allow_html=True)
    st.subheader("1️⃣ LOADING")
    st.markdown("## ⛏️ CAT 336 → CAT 777D")
    st.write("Excavator loading rocks")
    if stage==0: st.success("🔴 LIVE")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<div class="{"stage-active" if stage==1 else "stage-inactive"}">', unsafe_allow_html=True)
    st.subheader("2️⃣ HAULING")
    st.markdown("## 🚚 Haul Road")
    st.write("100 Tons to crusher")
    if stage==1: st.success("🔴 LIVE")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown(f'<div class="{"stage-active" if stage==2 else "stage-inactive"}">', unsafe_allow_html=True)
    st.subheader("3️⃣ CRUSHER")
    st.markdown("## 🏭 Primary Crusher")
    st.write("Dumping & crushing")
    if stage==2: st.success("🔴 LIVE")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# Equipment monitoring - ORIGINAL
col_a, col_b = st.columns([2,1])
with col_a:
    st.subheader("📊 Production Data")
    import pandas as pd
    df = pd.DataFrame({
        "Time": ["08:00", "09:00", "10:00", "11:00", "12:00"],
        "Excavator (TPH)": [120, 135, 142, 138, 145],
        "Dumper Trips": [12, 15, 18, 16, 19],
        "Crusher (TPH)": [110, 125, 128, 122, 130]
    })
    st.line_chart(df.set_index("Time"))
    st.dataframe(df, use_container_width=True)

with col_b:
    st.subheader("⚙️ Equipment Status")
    st.markdown("""
    - 🟢 EXC-01 CAT 336 - Loading
    - 🟢 Dumper 777D-01 - Hauling
    - 🟢 Dumper 777D-02 - Hauling
    - 🟡 Dumper 777D-03 - Queued
    - 🟢 Crusher - Running
    """)
    st.subheader("ESP32")
    esp = st.toggle("Connect ESP32")
    if esp:
        st.json({"stage": names[stage], "load": 142, "trips": 18})

st.caption("Original Project | Continuous 3-Stage | Equipment Monitoring | Fast Loading")
