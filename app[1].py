import streamlit as st
import random
from datetime import datetime
import os
import base64

st.set_page_config(layout="wide", page_title="Continuous Mine Ops - 3 Stage", page_icon="⛏️")

if 'esp32_connected' not in st.session_state:
    st.session_state.esp32_connected = False

st.markdown("""
<style>
.stage-active { border: 4px solid #00FF00 !important; box-shadow: 0 0 25px #00FF00 !important; transform: scale(1.02); border-radius:15px; padding:5px; }
.stage-inactive { opacity: 0.55; filter: grayscale(0.5); border-radius:15px; padding:5px; }
.cycle-bar { height: 12px; background: linear-gradient(90deg, #FF6B35 0%, #FFD700 33%, #00FF00 66%, #00BFFF 100%); border-radius: 10px; animation: moveBar 9s linear infinite; }
@keyframes moveBar { 0% { width: 0%; } 100% { width: 100%; } }
</style>
""", unsafe_allow_html=True)

st.title("⛏️ CONTINUOUS MINE OPERATIONS - 3 STAGE CYCLE")
st.caption(f"Live: {datetime.now().strftime('%H:%M:%S')}")

col_head2 = st.columns([1])[0]
esp32_toggle = st.toggle("Connect ESP32", value=st.session_state.esp32_connected)
st.session_state.esp32_connected = esp32_toggle

current_second = datetime.now().second % 9
active_stage = 0 if current_second < 3 else 1 if current_second < 6 else 2
stage_names = ["LOADING", "HAULING", "CRUSHER"]

load_weight = random.randint(90, 110)
haul_speed = random.randint(20, 30)
crusher_tph = random.randint(170, 220)

c1, c2, c3, c4 = st.columns(4)
c1.metric("CURRENT STAGE", stage_names[active_stage], f"Stage {active_stage+1}/3")
c2.metric("Load", f"{load_weight} Tons")
c3.metric("Speed", f"{haul_speed} km/h")
c4.metric("Crusher", f"{crusher_tph} TPH")

st.divider()

# --- FIXED VIDEO DISPLAY USING HTML - NO KEY ERROR ---
def show_video_html(video_file, vid_id):
    if os.path.exists(video_file):
        # Read file as base64 to embed directly - avoids path issues
        try:
            with open(video_file, "rb") as f:
                b64 = base64.b64encode(f.read()).decode()
            st.markdown(f"""
            <video id="{vid_id}" width="100%" autoplay loop muted playsinline style="border-radius:12px; max-height:220px; object-fit:cover;">
                <source src="data:video/mp4;base64,{b64}" type="video/mp4">
            </video>
            """, unsafe_allow_html=True)
            return True
        except Exception as e:
            st.error(f"Video read error: {e}")
            return False
    else:
        st.warning(f"{video_file} not found")
        return False

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f'<div class="{"stage-active" if active_stage==0 else "stage-inactive"}">', unsafe_allow_html=True)
    st.subheader("1️⃣ LOADING")
    show_video_html("01_loading[1].mp4", "vid_loading")
    if active_stage==0:
        st.success("🔴 LIVE: Bucket loading")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<div class="{"stage-active" if active_stage==1 else "stage-inactive"}">', unsafe_allow_html=True)
    st.subheader("2️⃣ HAULING")
    show_video_html("02_hauling[1].mp4", "vid_hauling")
    if active_stage==1:
        st.success("🔴 LIVE: On haul road")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown(f'<div class="{"stage-active" if active_stage==2 else "stage-inactive"}">', unsafe_allow_html=True)
    st.subheader("3️⃣ CRUSHER")
    show_video_html("03_crusher[1].mp4", "vid_crusher")
    if active_stage==2:
        st.success("🔴 LIVE: Rocks to crusher")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.caption("v6.3 FIXED - HTML video tag | No key error | Continuous | ESP32 Ready")
