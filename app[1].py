import streamlit as st
import random
from datetime import datetime

st.set_page_config(layout="wide", page_title="Mine Dashboard", page_icon="⛏️")

st.title("⛏️ CONTINUOUS MINE OPERATIONS - 3 STAGE")

# Continuous cycle - every 3 sec changes
sec = datetime.now().second % 9
stage = 0 if sec < 3 else 1 if sec < 6 else 2
names = ["LOADING", "HAULING", "CRUSHER"]

st.markdown("""
<style>
.haul-road { background: linear-gradient(to bottom, #FF6B35, #4A00E0); height: 250px; position: relative; overflow: hidden; border-radius: 15px; margin: 20px 0; }
.road { position: absolute; bottom: 0; width: 100%; height: 60px; background: #5D2E0F; border-top: 4px dashed #FFD700; }
.dumper { position: absolute; bottom: 25px; font-size: 60px; animation: move 6s linear infinite; }
@keyframes move { 0%{left:-100px} 100%{left:110%} }
.excav { position: absolute; bottom: 25px; left: 45%; font-size: 70px; }
.arm { position: absolute; bottom: 60px; left: 52%; font-size: 50px; animation: dig 2s ease-in-out infinite; transform-origin: left; }
@keyframes dig { 0%,100%{transform:rotate(0deg)} 50%{transform:rotate(-30deg)} }
.stage-active { border: 3px solid #00FF00; box-shadow: 0 0 20px #00FF00; }
.stage-inactive { opacity: 0.5; }
</style>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
c1.metric("STAGE", names[stage], f"{stage+1}/3")
c2.metric("Load", f"{random.randint(90,110)} Tons")
c3.metric("Speed", f"{random.randint(20,30)} km/h")
c4.metric("Crusher", f"{random.randint(170,220)} TPH")

# Animated haul road - NO VIDEO
st.markdown(f"""
<div class="haul-road">
    <div class="road"></div>
    <div class="dumper">🚚</div>
    <div class="excav">🚜</div>
    <div class="arm">🦾</div>
</div>
""", unsafe_allow_html=True)

# 3 stages
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="{"stage-active" if stage==0 else "stage-inactive"}" style="padding:10px; border-radius:10px; text-align:center;">', unsafe_allow_html=True)
    st.subheader("1️⃣ LOADING")
    st.markdown('<div style="font-size:80px; text-align:center;">⛏️</div>', unsafe_allow_html=True)
    st.write("Excavator loading CAT 777")
    if stage==0:
        st.success("LIVE")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<div class="{"stage-active" if stage==1 else "stage-inactive"}" style="padding:10px; border-radius:10px; text-align:center;">', unsafe_allow_html=True)
    st.subheader("2️⃣ HAULING")
    st.markdown('<div style="font-size:80px; text-align:center;">🚚</div>', unsafe_allow_html=True)
    st.write("100 Tons on haul road")
    if stage==1:
        st.success("LIVE")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown(f'<div class="{"stage-active" if stage==2 else "stage-inactive"}" style="padding:10px; border-radius:10px; text-align:center;">', unsafe_allow_html=True)
    st.subheader("3️⃣ CRUSHER")
    st.markdown('<div style="font-size:80px; text-align:center;">🏭</div>', unsafe_allow_html=True)
    st.write("Dumping to crusher")
    if stage==2:
        st.success("LIVE")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.caption("v7 SIMPLE | No video | No error | Continuous 3-stage | ESP32 Ready")
