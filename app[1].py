import streamlit as st
import random
from datetime import datetime

st.set_page_config(layout="wide")

st.title("⛏️ MINE OPS - DUSTY CONTINUOUS")

sec = datetime.now().second % 9
stage = 0 if sec < 3 else 1 if sec < 6 else 2
names = ["LOADING", "HAULING", "CRUSHER"]

c1, c2, c3 = st.columns(3)
c1.metric("STAGE", names[stage], f"{stage+1}/3")
c2.metric("Dust", f"{random.randint(75,95)}%")
c3.metric("TPH", f"{random.randint(180,210)}")

st.markdown("""
<style>
.box { height: 220px; background: linear-gradient(90deg, #8B4513, #D2B48C); border-radius: 15px; position: relative; overflow: hidden; margin: 15px 0; }
.icon { position: absolute; font-size: 60px; }
@keyframes m1 { 0%{left:-80px} 100%{left:110%} }
@keyframes m2 { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-15px)} }
</style>
<div class="box">
  <div class="icon" style="bottom:30px; animation: m1 5s linear infinite;">🚚💨</div>
  <div class="icon" style="bottom:30px; left:45%; animation: m2 2s infinite;">⛏️💨</div>
  <div class="icon" style="bottom:30px; right:20%; animation: m2 1s infinite;">🏭💨</div>
  <div style="position:absolute; bottom:10px; width:100%; text-align:center; color:white; font-weight:bold;">💨 Heavy Soil Dust - Continuous</div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("1️⃣ LOADING")
    st.markdown("## ⛏️💨")
    if stage==0: st.success("LIVE")
with col2:
    st.subheader("2️⃣ HAULING")
    st.markdown("## 🚚💨")
    if stage==1: st.success("LIVE")
with col3:
    st.subheader("3️⃣ CRUSHER")
    st.markdown("## 🏭💨")
    if stage==2: st.success("LIVE")

st.caption("Fast loading | Dusty | No video files | Continuous")
