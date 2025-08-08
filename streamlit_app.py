import streamlit as st
import time
import json
import os
from datetime import datetime, timedelta
import threading

# Configuration
CONFIG_FILE = "config.json"

def load_config():
    """Load configuration from file"""
    default_config = {
        "work_duration": 25,
        "break_duration": 5,
        "auto_start": True,
        "theme": "dark",
        "work_sessions_completed": 0,
        "break_sessions_completed": 0,
        "total_work_time": 0,
        "total_break_time": 0
    }
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                config = json.load(f)
                for key, value in default_config.items():
                    if key not in config:
                        config[key] = value
                return config
        except:
            pass
    
    return default_config

def save_config(config):
    """Save configuration to file"""
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=4)
    except Exception as e:
        st.error(f"Could not save config: {e}")

def format_time(seconds):
    """Format seconds into MM:SS"""
    mins, secs = divmod(int(seconds), 60)
    return f"{mins:02d}:{secs:02d}"

def format_duration(total_seconds):
    """Format total seconds into H:MM or MM:SS"""
    hours, remainder = divmod(int(total_seconds), 3600)
    mins, _ = divmod(remainder, 60)
    
    if hours > 0:
        return f"{hours}h {mins}m"
    else:
        return f"{mins}m"

def play_sound(sound_file):
    st.markdown(
        f"""
        <audio autoplay>
            <source src="{sound_file}" type="audio/wav">
        </audio>
        """,
        unsafe_allow_html=True
    )

# Initialize session state
if "config" not in st.session_state:
    st.session_state.config = load_config()

if "timer_active" not in st.session_state:
    st.session_state.timer_active = False

if "is_work_session" not in st.session_state:
    st.session_state.is_work_session = True

if "remaining_time" not in st.session_state:
    st.session_state.remaining_time = st.session_state.config["work_duration"] * 60

if "start_time" not in st.session_state:
    st.session_state.start_time = None

# App configuration
st.set_page_config(
    page_title="ConcenCy",
    page_icon="●",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Modern CSS with dark/light themes
theme = st.session_state.config["theme"]

if theme == "dark":
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 50%, #16213e 100%);
        color: #e8eaed;
        font-family: 'Inter', sans-serif;
    }
    
    .main-header {
        text-align: center;
        margin: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem;
        font-weight: 700;
        letter-spacing: -1px;
    }
    
    .timer-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 3rem 2rem;
        margin: 2rem 0;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .timer-status {
        font-size: 1rem;
        font-weight: 600;
        color: #64ffda;
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .timer-display {
        font-size: 4.5rem;
        font-weight: 300;
        color: #ffffff;
        margin: 1rem 0;
        font-family: 'Inter', monospace;
        letter-spacing: 4px;
    }
    
    .progress-bar {
        width: 100%;
        height: 4px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 2px;
        margin: 2rem 0;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #64ffda, #667eea);
        border-radius: 2px;
        transition: width 0.3s ease;
    }
    
    .control-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .control-btn {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 16px;
        padding: 1rem;
        color: #e8eaed;
        font-weight: 500;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .control-btn:hover {
        background: rgba(255, 255, 255, 0.15);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(100, 255, 218, 0.3);
    }
    
    .control-btn.primary {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
    }
    
    .control-btn.primary:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(118, 75, 162, 0.4);
    }
    
    .settings-panel {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
    }
    
    .settings-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #64ffda;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .stat-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: 700;
        color: #64ffda;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .toggle-switch {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display:none;}
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        color: #2d3748;
        font-family: 'Inter', sans-serif;
    }
    
    .main-header {
        text-align: center;
        margin: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem;
        font-weight: 700;
        letter-spacing: -1px;
    }
    
    .timer-container {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.8);
        border-radius: 24px;
        padding: 3rem 2rem;
        margin: 2rem 0;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    
    .timer-status {
        font-size: 1rem;
        font-weight: 600;
        color: #667eea;
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .timer-display {
        font-size: 4.5rem;
        font-weight: 300;
        color: #2d3748;
        margin: 1rem 0;
        font-family: 'Inter', monospace;
        letter-spacing: 4px;
    }
    
    .progress-bar {
        width: 100%;
        height: 4px;
        background: rgba(0, 0, 0, 0.1);
        border-radius: 2px;
        margin: 2rem 0;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #667eea, #764ba2);
        border-radius: 2px;
        transition: width 0.3s ease;
    }
    
    .control-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .control-btn {
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid rgba(0, 0, 0, 0.1);
        border-radius: 16px;
        padding: 1rem;
        color: #2d3748;
        font-weight: 500;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .control-btn:hover {
        background: rgba(255, 255, 255, 1);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
    }
    
    .control-btn.primary {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
    }
    
    .control-btn.primary:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(118, 75, 162, 0.4);
    }
    
    .settings-panel {
        background: rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.8);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
    }
    
    .settings-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #667eea;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .stat-card {
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.8);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #6b7280;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .toggle-switch {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.8);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display:none;}
    </style>
    """, unsafe_allow_html=True)

# Update timer if active
if st.session_state.timer_active and st.session_state.start_time:
    elapsed = time.time() - st.session_state.start_time
    duration = st.session_state.config["work_duration"] if st.session_state.is_work_session else st.session_state.config["break_duration"]
    st.session_state.remaining_time = max(0, (duration * 60) - elapsed)
    
    # Check if timer finished
    if st.session_state.remaining_time <= 0:
        st.session_state.timer_active = False
        
        # Play sound notification
        if st.session_state.is_work_session:
            play_sound("sounds/work_end.wav")
        else:
            play_sound("sounds/break_end.wav")
        
        # Update stats
        if st.session_state.is_work_session:
            st.session_state.config["work_sessions_completed"] += 1
            st.session_state.config["total_work_time"] += st.session_state.config["work_duration"] * 60
        else:
            st.session_state.config["break_sessions_completed"] += 1
            st.session_state.config["total_break_time"] += st.session_state.config["break_duration"] * 60
        
        # Switch session type
        st.session_state.is_work_session = not st.session_state.is_work_session
        
        # Save config
        save_config(st.session_state.config)
        
        # Auto-start next session if enabled
        if st.session_state.config["auto_start"]:
            st.session_state.timer_active = True
            st.session_state.start_time = time.time()
            duration = st.session_state.config["work_duration"] if st.session_state.is_work_session else st.session_state.config["break_duration"]
            st.session_state.remaining_time = duration * 60

# Header
st.markdown('<h1 class="main-header">ConcenCy</h1>', unsafe_allow_html=True)

# Timer Container
duration = st.session_state.config["work_duration"] if st.session_state.is_work_session else st.session_state.config["break_duration"]
total_time = duration * 60
progress = 1 - (st.session_state.remaining_time / total_time) if total_time > 0 else 0

if st.session_state.timer_active:
    status = "FOCUS MODE" if st.session_state.is_work_session else "BREAK TIME"
else:
    status = "READY"

if st.session_state.remaining_time > 0:
    timer_text = format_time(st.session_state.remaining_time)
else:
    timer_text = format_time(duration * 60)

st.markdown(f'''
<div class="timer-container">
    <div class="timer-status">{status}</div>
    <div class="timer-display">{timer_text}</div>
    <div class="progress-bar">
        <div class="progress-fill" style="width: {progress * 100}%"></div>
    </div>
</div>
''', unsafe_allow_html=True)

# Control Buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("START", use_container_width=True, type="primary" if not st.session_state.timer_active else "secondary"):
        if not st.session_state.timer_active:
            st.session_state.timer_active = True
            st.session_state.start_time = time.time()
            duration = st.session_state.config["work_duration"] if st.session_state.is_work_session else st.session_state.config["break_duration"]
            st.session_state.remaining_time = duration * 60
            st.rerun()

with col2:
    if st.button("PAUSE", use_container_width=True):
        if st.session_state.timer_active:
            st.session_state.timer_active = False
            st.session_state.start_time = None
            st.rerun()

with col3:
    if st.button("RESET", use_container_width=True):
        st.session_state.timer_active = False
        st.session_state.is_work_session = True
        st.session_state.start_time = None
        st.session_state.remaining_time = st.session_state.config["work_duration"] * 60
        st.rerun()

# Settings Panel
st.markdown('''
<div class="settings-panel">
    <div class="settings-title">Configuration</div>
</div>
''', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    work_duration = st.slider(
        "Focus Duration",
        min_value=1,
        max_value=120,
        value=st.session_state.config["work_duration"],
        key="work_slider",
        help="Duration of focus sessions in minutes"
    )
    
    if work_duration != st.session_state.config["work_duration"]:
        st.session_state.config["work_duration"] = work_duration
        if not st.session_state.timer_active and st.session_state.is_work_session:
            st.session_state.remaining_time = work_duration * 60
        save_config(st.session_state.config)

with col2:
    break_duration = st.slider(
        "Break Duration",
        min_value=1,
        max_value=60,
        value=st.session_state.config["break_duration"],
        key="break_slider",
        help="Duration of break sessions in minutes"
    )
    
    if break_duration != st.session_state.config["break_duration"]:
        st.session_state.config["break_duration"] = break_duration
        if not st.session_state.timer_active and not st.session_state.is_work_session:
            st.session_state.remaining_time = break_duration * 60
        save_config(st.session_state.config)

# Options with modern toggles
col1, col2 = st.columns(2)

with col1:
    auto_start = st.checkbox("Auto-start cycles", value=st.session_state.config["auto_start"])
    if auto_start != st.session_state.config["auto_start"]:
        st.session_state.config["auto_start"] = auto_start
        save_config(st.session_state.config)

with col2:
    dark_theme = st.checkbox("Dark theme", value=st.session_state.config["theme"] == "dark")
    if dark_theme != (st.session_state.config["theme"] == "dark"):
        st.session_state.config["theme"] = "dark" if dark_theme else "light"
        save_config(st.session_state.config)
        st.rerun()

# Statistics
work_time_str = format_duration(st.session_state.config["total_work_time"])
break_time_str = format_duration(st.session_state.config["total_break_time"])

st.markdown(f'''
<div class="stats-grid">
    <div class="stat-card">
        <div class="stat-value">{st.session_state.config["work_sessions_completed"]}</div>
        <div class="stat-label">Focus Sessions</div>
    </div>
    <div class="stat-card">
        <div class="stat-value">{st.session_state.config["break_sessions_completed"]}</div>
        <div class="stat-label">Break Sessions</div>
    </div>
    <div class="stat-card">
        <div class="stat-value">{work_time_str}</div>
        <div class="stat-label">Total Focus</div>
    </div>
    <div class="stat-card">
        <div class="stat-value">{break_time_str}</div>
        <div class="stat-label">Total Break</div>
    </div>
</div>
''', unsafe_allow_html=True)

# Auto-refresh for active timer
if st.session_state.timer_active:
    time.sleep(1)
    st.rerun()