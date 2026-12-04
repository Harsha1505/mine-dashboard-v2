import streamlit as st
import random
from datetime import datetime
import os

st.set_page_config(layout="wide", page_title="Mine Dashboard - Dusty", page_icon="⛏️")

if 'esp32_connected' not in st.session_state:
    st.session_state.esp32_connected = False

st.title("⛏️ CONTINUOUS MINE OPS - DUSTY 3 STAGE")
st.caption(f"Live: {datetime.now().strftime('%H:%M:%S')} | Heavy Soil Dust")

# ESP32
esp32_toggle = st.toggle("Connect ESP32", value=st.session_state.esp32_connected)
st.session_state.esp32_connected = esp32_toggle

sec = datetime.now().second % 9
active_stage = 0 if sec < 3 else 1 if sec < 6 else 2
stage_names = ["LOADING", "HAULING", "CRUSHER"]

c1, c2, c3, c4 = st.columns(4)
c1.metric("STAGE", stage_names[active_stage], f"{active_stage+1}/3")
c2.metric("Load", f"{random.randint(95,105)} Tons")
c3.metric("Dust PM10", f"{random.randint(75,95)}%")
c4.metric("Crusher", f"{random.randint(180,210)} TPH")

# Dusty GIF - if exists show, else CSS animation
if os.path.exists("mine_continuous_DUSTY.gif"):
    st.image("mine_continuous_DUSTY.gif", caption="Continuous Dusty Operation - Loading → Hauling → Crusher")
else:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #8B4513, #D2B48C); height: 300px; border-radius:15px; position:relative; overflow:hidden;">
        <div style="position:absolute; top:50%; left:20%; font-size:80px; animation: dust1 2s infinite;">⛏️</div>
        <div style="position:absolute; top:50%; left:50%; font-size:80px; animation: dust2 3s infinite;">🚚</div>
        <div style="position:absolute; top:50%; left:80%; font-size:80px; animation: dust3 1s infinite;">🏭</div>
        <div style="position:absolute; bottom:20px; width:100%; text-align:center; color:white; font-weight:bold;">💨 Heavy Soil Dust Effect - Continuous Loop</div>
    </div>
    <style>
    @keyframes dust1 { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-10px)} }
    @keyframes dust2 { 0%{transform:translateX(-50px)} 100%{transform:translateX(50px)} }
    @keyframes dust3 { 0%,100%{transform:scale(1)} 50%{transform:scale(1.2)} }
    </style>
    """, unsafe_allow_html=True)

st.divider()

# 3 stages with dusty images
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("1️⃣ LOADING - Dusty")
    st.markdown('<div style="font-size:80px; text-align:center;">⛏️💨</div>', unsafe_allow_html=True)
    st.caption("Heavy dust when loading")
    if active_stage==0:
        st.success("LIVE: Dust 85%")

with col2:
    st.subheader("2️⃣ HAULING - Dust Trail")
    st.markdown('<div style="font-size:80px; text-align:center;">🚚💨</div>', unsafe_allow_html=True)
    st.caption("Massive dust trail")
    if active_stage==1:
        st.success("LIVE: Dust trail")

with col3:
    st.subheader("3️⃣ CRUSHER - Explosion")
    st.markdown('<div style="font-size:80px; text-align:center;">🏭💨</div>', unsafe_allow_html=True)
    st.caption("Dust explosion at crusher")
    if active_stage==2:
        st.success("LIVE: Dust explosion")

st.caption("v8.0 DUSTY | Heavy Soil Dust | Continuous | ESP32 Ready")
