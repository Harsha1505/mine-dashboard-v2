
import streamlit as st
import time
import random
import pandas as pd
from datetime import datetime

st.set_page_config(layout="wide", page_title="Continuous Mine Ops - 3 Stage", page_icon="⛏️")

# ESP32 Mode detection - query param or toggle
if 'esp32_connected' not in st.session_state:
    st.session_state.esp32_connected = False
if 'cycle_stage' not in st.session_state:
    st.session_state.cycle_stage = 0  # 0=loading, 1=hauling, 2=crusher

st.markdown("""
<style>
.stage-active {
    border: 4px solid #00FF00 !important;
    box-shadow: 0 0 25px #00FF00 !important;
    transform: scale(1.03);
    transition: all 0.5s ease;
}
.stage-inactive {
    opacity: 0.45;
    filter: grayscale(0.6);
}
.cycle-bar {
    height: 12px;
    background: linear-gradient(90deg, #FF6B35 0%, #FFD700 33%, #00FF00 66%, #00BFFF 100%);
    border-radius: 10px;
    animation: moveBar 9s linear infinite;
}
@keyframes moveBar {
    0% { width: 0%; }
    100% { width: 100%; }
}
.esp32-badge {
    padding: 8px 16px; border-radius: 20px; font-weight: bold; display: inline-block;
}
.esp32-on { background: #00FF00; color: black; }
.esp32-off { background: #FF4444; color: white; }
</style>
""", unsafe_allow_html=True)

# Top Bar
col_head1, col_head2 = st.columns([3,1])
with col_head1:
    st.title("⛏️ CONTINUOUS MINE OPERATIONS - 3 STAGE CYCLE")
    st.caption(f"Live: {datetime.now().strftime('%H:%M:%S')} | Cycle: Loading → Hauling → Crusher → Repeat")

with col_head2:
    st.write("### ESP32 Status")
    esp32_toggle = st.toggle("Connect ESP32", value=st.session_state.esp32_connected)
    st.session_state.esp32_connected = esp32_toggle
    if esp32_toggle:
        st.markdown('<div class="esp32-badge esp32-on">🟢 ESP32 CONNECTED - LIVE DATA</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="esp32-badge esp32-off">🔴 DEMO MODE - SIMULATED</div>', unsafe_allow_html=True)

# Continuous cycle bar
st.markdown("#### 🔄 Continuous Cycle Progress (9 sec loop)")
st.markdown('<div style="background:#222; border-radius:10px; padding:4px;"><div class="cycle-bar"></div></div>', unsafe_allow_html=True)

# Auto cycle logic - using javascript auto refresh every 3 sec
st.markdown("""
<script>
// Auto cycle every 3 seconds
setTimeout(function(){
    window.location.reload();
}, 3000);
</script>
""", unsafe_allow_html=True)

# Increment stage based on time for demo continuity
current_second = datetime.now().second % 9
if current_second < 3:
    active_stage = 0
elif current_second < 6:
    active_stage = 1
else:
    active_stage = 2

stage_names = ["LOADING", "HAULING", "CRUSHER"]
stage_icons = ["⛏️", "🚚", "🏭"]

# Metrics - If ESP32 connected, show live sensor values, else demo random
if st.session_state.esp32_connected:
    # Simulate ESP32 live readings (in real case, would fetch from API/MQTT)
    load_weight = random.randint(95, 105)
    haul_speed = random.randint(22, 28)
    crusher_tph = random.randint(180, 210)
    st.info("📡 Fetching from ESP32: http://192.168.1.100/sensors (Mock - Replace with your ESP32 endpoint)")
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

# 3 Videos - Highlight active
col1, col2, col3 = st.columns(3)

with col1:
    border_class = "stage-active" if active_stage==0 else "stage-inactive"
    st.markdown(f'<div class="{border_class}" style="border-radius:15px; overflow:hidden;">', unsafe_allow_html=True)
    st.subheader("1️⃣ LOADING - Excavator")
    st.video("01_loading.mp4", autoplay=True, loop=True, muted=True)
    if active_stage==0:
        st.success("🔴 LIVE: Bucket loading CAT 777")
    else:
        st.caption("Standby - Waiting for cycle")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    border_class = "stage-active" if active_stage==1 else "stage-inactive"
    st.markdown(f'<div class="{border_class}" style="border-radius:15px; overflow:hidden;">', unsafe_allow_html=True)
    st.subheader("2️⃣ HAULING - CAT 777")
    st.video("02_hauling.mp4", autoplay=True, loop=True, muted=True)
    if active_stage==1:
        st.success("🔴 LIVE: 100 Tons on haul road")
    else:
        st.caption("Standby - Dumper returning")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    border_class = "stage-active" if active_stage==2 else "stage-inactive"
    st.markdown(f'<div class="{border_class}" style="border-radius:15px; overflow:hidden;">', unsafe_allow_html=True)
    st.subheader("3️⃣ CRUSHER - Dumping")
    st.video("03_crusher.mp4", autoplay=True, loop=True, muted=True)
    if active_stage==2:
        st.success("🔴 LIVE: Rocks entering crusher, dust suppression ON")
    else:
        st.caption("Standby - Crusher ready")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# Flow diagram
st.subheader("🔁 Continuous Flow Logic (Demo + ESP32 Same)")
st.code("""
LOOP FOREVER:
  Stage 1 LOADING (3 sec) -> Weight sensor ESP32: load cell > 90T ? -> Trigger Haul
  Stage 2 HAULING (3 sec) -> GPS / Speed ESP32: distance 2.8km -> Trigger Crusher
  Stage 3 CRUSHER (3 sec) -> Vibration / Current sensor ESP32: crusher motor ON -> Back to Loading
  
  ESP32 OFF = Demo auto-cycles every 3 sec
  ESP32 ON  = Real sensor triggers stage change (MQTT/HTTP)
""", language="python")

# Bottom data
col_a, col_b = st.columns([2,1])
with col_a:
    st.subheader("📈 Cycle Performance")
    df = pd.DataFrame({
        "Cycle": list(range(1, 11)),
        "Loading Time (s)": [random.randint(175, 185) for _ in range(10)],
        "Hauling Time (s)": [random.randint(420, 480) for _ in range(10)],
        "Crusher Time (s)": [random.randint(120, 140) for _ in range(10)],
    })
    st.line_chart(df.set_index("Cycle"))
    st.dataframe(df, use_container_width=True)

with col_b:
    st.subheader("🛰️ ESP32 Integration Guide")
    st.markdown("""
    **When ESP32 Connected:**
    ```cpp
    // ESP32 sends JSON:
    {
      "stage": 1,
      "weight": 98.5,
      "speed": 24,
      "crusher_amps": 45
    }
    ```
    **Streamlit reads:**
    - `requests.get("http://esp32.local/data")`
    - Or MQTT: `mine/fleet/status`
    
    **Current Mode:**
    """)
    if st.session_state.esp32_connected:
        st.json({"stage": stage_names[active_stage], "weight": load_weight, "speed": haul_speed, "crusher_tph": crusher_tph, "timestamp": datetime.now().isoformat()})
    else:
        st.warning("Demo mode - Toggle ESP32 ON to see live JSON")

st.caption("v5.0 | Continuous 3-Stage Loop | ESP32 Ready | Auto 9-sec Cycle | Harsha Mine Ops")
