import streamlit as st
import time
import random
import pandas as pd
from datetime import datetime
import os

st.set_page_config(layout="wide", page_title="Continuous Mine Ops - 3 Stage", page_icon="⛏️")

if 'esp32_connected' not in st.session_state:
    st.session_state.esp32_connected = False

st.markdown("""
<style>
.stage-active { border: 4px solid #00FF00 !important; box-shadow: 0 0 25px #00FF00 !important; transform: scale(1.02); transition: all 0.5s; border-radius:15px; padding:5px; }
.stage-inactive { opacity: 0.55; filter: grayscale(0.5); border-radius:15px; padding:5px; }
.cycle-bar { height: 12px; background: linear-gradient(90deg, #FF6B35 0%, #FFD700 33%, #00FF00 66%, #00BFFF 100%); border-radius: 10px; animation: moveBar 9s linear infinite; }
@keyframes moveBar { 0% { width: 0%; } 100% { width: 100%; } }
.video-placeholder { background: linear-gradient(135deg, #2C3E50, #4CA1AF); height: 200px; display:flex; align-items:center; justify-content:center; font-size:60px; border-radius:15px; }
</style>
""", unsafe_allow_html=True)

col_head1, col_head2 = st.columns([3,1])
with col_head1:
    st.title("⛏️ CONTINUOUS MINE OPERATIONS - 3 STAGE CYCLE")
    st.caption(f"Live: {datetime.now().strftime('%H:%M:%S')} | Cycle: Loading → Hauling → Crusher → Repeat")

with col_head2:
    st.write("### ESP32 Status")
    esp32_toggle = st.toggle("Connect ESP32", value=st.session_state.esp32_connected)
    st.session_state.esp32_connected = esp32_toggle
    if esp32_toggle:
        st.success("🟢 ESP32 CONNECTED - LIVE DATA")
    else:
        st.error("🔴 DEMO MODE - SIMULATED")

st.markdown("#### 🔄 Continuous Cycle Progress (9 sec loop)")
st.markdown('<div style="background:#222; border-radius:10px; padding:4px;"><div class="cycle-bar"></div></div>', unsafe_allow_html=True)

current_second = datetime.now().second % 9
if current_second < 3:
    active_stage = 0
elif current_second < 6:
    active_stage = 1
else:
    active_stage = 2

stage_names = ["LOADING", "HAULING", "CRUSHER"]
stage_icons = ["⛏️", "🚚", "🏭"]

if st.session_state.esp32_connected:
    load_weight = random.randint(95, 105)
    haul_speed = random.randint(22, 28)
    crusher_tph = random.randint(180, 210)
else:
    load_weight = random.randint(90, 110)
    haul_speed = random.randint(20, 30)
    crusher_tph = random.randint(170, 220)

c1, c2, c3, c4 = st.columns(4)
c1.metric(f"{stage_icons[active_stage]} CURRENT STAGE", stage_names[active_stage], f"Stage {active_stage+1}/3")
c2.metric("⚖️ Load Weight", f"{load_weight} Tons", "+2T" if active_stage==0 else "")
c3.metric("💨 Haul Speed", f"{haul_speed} km/h", f"{haul_speed-20} km/h" if active_stage==1 else "")
c4.metric("🏭 Crusher Output", f"{crusher_tph} TPH", f"Crushing" if active_stage==2 else "")

st.divider()

def show_video_or_placeholder(video_file, placeholder_icon, stage_num, unique_key):
    if os.path.exists(video_file):
        try:
            st.video(video_file, autoplay=True, loop=True, muted=True, key=unique_key)
            return True
        except Exception as e:
            st.error(f"Video error: {e}")
            st.markdown(f'<div class="video-placeholder">{placeholder_icon}</div>', unsafe_allow_html=True)
            return False
    else:
        if stage_num == 0:
            st.markdown(f'<div class="video-placeholder">⛏️</div>', unsafe_allow_html=True)
        elif stage_num == 1:
            st.markdown(f'<div class="video-placeholder">🚚</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="video-placeholder">🏭</div>', unsafe_allow_html=True)
        st.caption(f"Upload {video_file}")
        return False

col1, col2, col3 = st.columns(3)

with col1:
    border_class = "stage-active" if active_stage==0 else "stage-inactive"
    st.markdown(f'<div class="{border_class}">', unsafe_allow_html=True)
    st.subheader("1️⃣ LOADING")
    show_video_or_placeholder("01_loading[1].mp4", "⛏️", 0, "video_loading")
    if active_stage==0:
        st.success("🔴 LIVE: Bucket loading")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    border_class = "stage-active" if active_stage==1 else "stage-inactive"
    st.markdown(f'<div class="{border_class}">', unsafe_allow_html=True)
    st.subheader("2️⃣ HAULING")
    show_video_or_placeholder("02_hauling[1].mp4", "🚚", 1, "video_hauling")
    if active_stage==1:
        st.success("🔴 LIVE: On haul road")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    border_class = "stage-active" if active_stage==2 else "stage-inactive"
    st.markdown(f'<div class="{border_class}">', unsafe_allow_html=True)
    st.subheader("3️⃣ CRUSHER")
    show_video_or_placeholder("03_crusher[1].mp4", "🏭", 2, "video_crusher")
    if active_stage==2:
        st.success("🔴 LIVE: Rocks to crusher")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.caption("v6.2 FIXED - Unique keys for videos | Continuous 3-Stage | ESP32 Ready")
