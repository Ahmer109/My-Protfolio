import streamlit as st
import pandas as pd
import numpy as np
import requests
import json
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Ahmer ALI | Flutter & Python Developer",
    # page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Safe Lottie animation loader
def load_lottie_url(url: str):
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            return r.json()
    except:
        return None
    return None

# Advanced fallback animation
fallback_animation = {
    "v": "5.5.9",
    "fr": 60,
    "ip": 0,
    "op": 120,
    "w": 500,
    "h": 500,
    "nm": "Code Animation",
    "ddd": 0,
    "assets": [],
    "layers": [{
        "ddd": 0,
        "ind": 1,
        "ty": 4,
        "nm": "Shape",
        "sr": 1,
        "ks": {
            "o": {"a": 0, "k": 100},
            "r": {"a": 1, "k": [
                {"i": {"x": [0.833], "y": [0.833]}, "o": {"x": [0.167], "y": [0.167]}, "t": 0, "s": [0]},
                {"t": 120, "s": [360]}
            ]},
            "p": {"a": 0, "k": [250, 250, 0]},
            "a": {"a": 0, "k": [0, 0, 0]},
            "s": {"a": 1, "k": [
                {"i": {"x": [0.833, 0.833, 0.833], "y": [0.833, 0.833, 0.833]}, "o": {"x": [0.167, 0.167, 0.167], "y": [0.167, 0.167, 0.167]}, "t": 0, "s": [100, 100, 100]},
                {"i": {"x": [0.833, 0.833, 0.833], "y": [0.833, 0.833, 0.833]}, "o": {"x": [0.167, 0.167, 0.167], "y": [0.167, 0.167, 0.167]}, "t": 60, "s": [120, 120, 100]},
                {"t": 120, "s": [100, 100, 100]}
            ]}
        },
        "ao": 0,
        "shapes": [{
            "ty": "gr",
            "it": [
                {"ty": "rc", "p": {"a": 0, "k": [0, 0]}, "s": {"a": 0, "k": [100, 100]}, "r": {"a": 0, "k": 20}},
                {"ty": "st", "c": {"a": 0, "k": [0.4, 0.9, 1, 1]}, "o": {"a": 0, "k": 100}, "w": {"a": 0, "k": 6}},
                {"ty": "fl", "c": {"a": 0, "k": [0.1, 0.2, 0.4, 0.8]}, "o": {"a": 0, "k": 80}},
                {"ty": "tr", "p": {"a": 0, "k": [0, 0]}, "a": {"a": 0, "k": [0, 0]}, "s": {"a": 0, "k": [100, 100]}, "r": {"a": 0, "k": 0}, "o": {"a": 0, "k": 100}}
            ]
        }],
        "ip": 0,
        "op": 120,
        "st": 0,
        "bm": 0
    }]
}

# Ultra-Modern CSS with Advanced Animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');
    
    * {
        font-family: 'Space Grotesk', sans-serif;
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    /* Advanced Animated Mesh Background */
    .main {
        background: #0a0a0f;
        position: relative;
        overflow-x: hidden;
    }
       /* Remove Streamlit's default header/footer but keep sidebar toggle */
header[data-testid="stHeader"] {
    background: transparent !important;
    height: 3rem !important;
}
    
    .main::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: 
            radial-gradient(circle at 20% 50%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(138, 43, 226, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 40% 20%, rgba(0, 191, 255, 0.2) 0%, transparent 50%);
        animation: meshMove 20s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes meshMove {
        0%, 100% { transform: translate(0, 0) scale(1); }
        33% { transform: translate(50px, -50px) scale(1.1); }
        66% { transform: translate(-50px, 50px) scale(0.9); }
    }
    
    /* Floating Grid Lines */
    .grid-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            linear-gradient(rgba(100, 255, 218, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(100, 255, 218, 0.03) 1px, transparent 1px);
        background-size: 50px 50px;
        animation: gridSlide 30s linear infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes gridSlide {
        0% { transform: translate(0, 0); }
        100% { transform: translate(50px, 50px); }
    }
    
    /* Name Loading Animation */
    @keyframes nameReveal {
        0% {
            opacity: 0;
            transform: translateY(50px) scale(0.8);
            filter: blur(10px);
        }
        20% {
            opacity: 0.3;
            transform: translateY(40px) scale(0.85);
            filter: blur(8px);
        }
        40% {
            opacity: 0.6;
            transform: translateY(20px) scale(0.9);
            filter: blur(4px);
        }
        60% {
            opacity: 0.8;
            transform: translateY(10px) scale(0.95);
            filter: blur(2px);
        }
        80% {
            opacity: 0.9;
            transform: translateY(5px) scale(0.98);
            filter: blur(1px);
        }
        100% {
            opacity: 1;
            transform: translateY(0) scale(1);
            filter: blur(0);
        }
    }
    
    /* Holographic Text Effect */
    .holographic-text {
        background: linear-gradient(45deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #4facfe 75%, #00f2fe 100%);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: holoShift 4s linear infinite;
        filter: drop-shadow(0 0 20px rgba(102, 126, 234, 0.5));
    }
    
    @keyframes holoShift {
        0% { background-position: 0% 50%; filter: hue-rotate(0deg); }
        50% { background-position: 100% 50%; filter: hue-rotate(45deg); }
        100% { background-position: 0% 50%; filter: hue-rotate(0deg); }
    }
    
    /* Cyber Hero Header with Loading Animation */
    .cyber-hero {
        font-size: clamp(3rem, 8vw, 6rem);
        font-weight: 800;
        text-align: center;
        margin: 0;
        position: relative;
        animation: 
            nameReveal 1.5s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards,
            glitchPulse 3s ease-in-out infinite 1.5s;
        opacity: 0;
    }
    
    @keyframes glitchPulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.02); }
    }
    
    .cyber-hero::before {
        content: attr(data-text);
        position: absolute;
        left: 2px;
        top: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(45deg, #ff00ff, #00ffff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        opacity: 0.3;
        animation: glitch1 2.5s infinite 1.5s;
    }
    
    @keyframes glitch1 {
        0%, 100% { transform: translate(0); }
        20% { transform: translate(-2px, 2px); }
        40% { transform: translate(-2px, -2px); }
        60% { transform: translate(2px, 2px); }
        80% { transform: translate(2px, -2px); }
    }
    
    /* Neon Subtitle */
    .neon-subtitle {
        font-size: clamp(1.2rem, 3vw, 2rem);
        text-align: center;
        color: #64ffda;
        text-shadow: 
            0 0 10px rgba(100, 255, 218, 0.8),
            0 0 20px rgba(100, 255, 218, 0.6),
            0 0 30px rgba(100, 255, 218, 0.4),
            0 0 40px rgba(100, 255, 218, 0.2);
        animation: neonPulse 2s ease-in-out infinite;
        font-family: 'JetBrains Mono', monospace;
        letter-spacing: 0.1em;
    }
    
    @keyframes neonPulse {
        0%, 100% { text-shadow: 0 0 10px rgba(100, 255, 218, 0.8), 0 0 20px rgba(100, 255, 218, 0.6); }
        50% { text-shadow: 0 0 20px rgba(100, 255, 218, 1), 0 0 30px rgba(100, 255, 218, 0.8), 0 0 40px rgba(100, 255, 218, 0.6); }
    }
    
    /* 3D Section Headers */
    .section-3d {
        font-size: clamp(2rem, 5vw, 3.5rem);
        font-weight: 800;
        margin: 60px 0 40px 0;
        position: relative;
        display: inline-block;
        transform-style: preserve-3d;
        perspective: 1000px;
        animation: float3D 4s ease-in-out infinite;
    }
    
    @keyframes float3D {
        0%, 100% { transform: translateY(0px) rotateX(0deg); }
        50% { transform: translateY(-10px) rotateX(5deg); }
    }
    
    .section-3d::after {
        content: '';
        position: absolute;
        bottom: -10px;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
        border-radius: 2px;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.5);
        animation: underlineExpand 2s ease-in-out infinite;
    }
    
    @keyframes underlineExpand {
        0%, 100% { width: 80%; left: 10%; }
        50% { width: 100%; left: 0%; }
    }
    
    /* Glassmorphic Cards with 3D Transform */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px) saturate(180%);
        border-radius: 20px;
        padding: 35px;
        margin: 25px 0;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 
            0 8px 32px 0 rgba(31, 38, 135, 0.37),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.1);
        transition: all 0.5s cubic-bezier(0.23, 1, 0.320, 1);
        position: relative;
        overflow: hidden;
        transform-style: preserve-3d;
    }
    
    .glass-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, 
            transparent 30%, 
            rgba(100, 255, 218, 0.1) 50%, 
            transparent 70%);
        transform: rotate(45deg);
        transition: 0.6s;
    }
    
    .glass-card:hover {
        transform: translateY(-15px) scale(1.02) rotateX(5deg);
        border-color: rgba(100, 255, 218, 0.5);
        box-shadow: 
            0 20px 60px rgba(100, 255, 218, 0.3),
            0 0 40px rgba(102, 126, 234, 0.2),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.2);
    }
    
    .glass-card:hover::before {
        left: 150%;
    }
    
    /* Magnetic Hover Effect for Project Cards */
    .project-magnetic {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(15px);
        border-radius: 25px;
        padding: 40px;
        margin: 30px 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.4s cubic-bezier(0.23, 1, 0.320, 1);
        position: relative;
        overflow: hidden;
        cursor: pointer;
    }
    
    .project-magnetic::after {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(102, 126, 234, 0.2) 0%, transparent 70%);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .project-magnetic:hover::after {
        width: 500px;
        height: 500px;
    }
    
    .project-magnetic:hover {
        transform: translateY(-20px) scale(1.03);
        border-color: rgba(102, 126, 234, 0.6);
        box-shadow: 
            0 30px 70px rgba(102, 126, 234, 0.4),
            0 0 50px rgba(138, 43, 226, 0.3);
    }
    
    /* Animated Tech Tags */
    .tech-bubble {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.8), rgba(118, 75, 162, 0.8));
        color: white;
        padding: 8px 18px;
        border-radius: 25px;
        font-size: 0.85rem;
        margin: 6px 6px 6px 0;
        display: inline-block;
        font-weight: 600;
        position: relative;
        overflow: hidden;
        transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .tech-bubble::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        background: rgba(255, 255, 255, 0.3);
        border-radius: 50%;
        transform: translate(-50%, -50%);
        transition: width 0.4s, height 0.4s;
    }
    
    .tech-bubble:hover {
        transform: translateY(-5px) scale(1.15);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
    }
    
    .tech-bubble:hover::before {
        width: 200px;
        height: 200px;
    }
    
    /* Skill Progress with Gradient Animation */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb) !important;
        background-size: 200% 100%;
        animation: progressFlow 2s linear infinite;
        box-shadow: 0 2px 10px rgba(102, 126, 234, 0.5);
    }
    
    @keyframes progressFlow {
        0% { background-position: 0% 50%; }
        100% { background-position: 200% 50%; }
    }
    
    /* Contact Cards with Lift Effect */
    .contact-lift {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 35px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
    }
    
    .contact-lift::before {
        content: '';
        position: absolute;
        inset: 0;
        border-radius: 20px;
        padding: 2px;
        background: linear-gradient(45deg, #667eea, #764ba2, #f093fb);
        -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
        -webkit-mask-composite: xor;
        mask-composite: exclude;
        opacity: 0;
        transition: opacity 0.4s;
    }
    
    .contact-lift:hover {
        transform: translateY(-15px) scale(1.05);
        box-shadow: 0 20px 50px rgba(100, 255, 218, 0.3);
    }
    
    .contact-lift:hover::before {
        opacity: 1;
    }
    
    /* Experience Timeline Effect */
    .timeline-card {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 30px;
        margin: 20px 0;
        border-left: 4px solid #64ffda;
        transition: all 0.4s ease;
        position: relative;
    }
    
    .timeline-card::before {
        content: '';
        position: absolute;
        left: -12px;
        top: 50%;
        transform: translateY(-50%);
        width: 20px;
        height: 20px;
        background: #64ffda;
        border-radius: 50%;
        box-shadow: 0 0 20px rgba(100, 255, 218, 0.8);
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { box-shadow: 0 0 20px rgba(100, 255, 218, 0.8); }
        50% { box-shadow: 0 0 30px rgba(100, 255, 218, 1), 0 0 40px rgba(100, 255, 218, 0.6); }
    }
    
    .timeline-card:hover {
        transform: translateX(15px);
        border-left-width: 6px;
        box-shadow: 0 10px 40px rgba(100, 255, 218, 0.2);
    }
    
    /* Animated Separator */
    .cyber-divider {
        height: 2px;
        background: linear-gradient(90deg, 
            transparent 0%, 
            rgba(100, 255, 218, 0.5) 25%, 
            rgba(102, 126, 234, 0.8) 50%, 
            rgba(100, 255, 218, 0.5) 75%, 
            transparent 100%);
        margin: 50px 0;
        position: relative;
        animation: dividerFlow 3s linear infinite;
        background-size: 200% 100%;
    }
    
    @keyframes dividerFlow {
        0% { background-position: 0% 50%; }
        100% { background-position: 200% 50%; }
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #667eea, #764ba2);
        border-radius: 10px;
        box-shadow: 0 0 10px rgba(102, 126, 234, 0.5);
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #764ba2, #f093fb);
    }
    
    /* Text Reveal Animation */
    .reveal-text {
        animation: revealUp 1s ease-out forwards;
        opacity: 0;
    }
    
    @keyframes revealUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Hover Glow for Icons */
    .icon-glow {
        margin-top: 40px;
        transition: all 0.3s ease;
        display: inline-block;
    }
    
    .icon-glow:hover {
        filter: drop-shadow(0 0 15px rgba(100, 255, 218, 0.8));
        transform: scale(1.3) rotate(360deg);
    }
    
    /* Hide Streamlit header and footer */
    .stApp > header {
        display: none;
    }
    
    #MainMenu {
        display: none;
    }
    
    footer {
        display: none;
    }
    
    .stApp > footer {
        display: none;
    }
</style>

<div class="grid-overlay"></div>
""", unsafe_allow_html=True)


# Modern dark tech theme
st.markdown("""
    <style>
    .main, .stApp {
        background-color: #0A0A0A;
    }
    # h1, h2, h3 {
    #     color: #00D4FF;
    #     border-left: 4px solid #00D4FF;
    #     padding-left: 10px;
    # }
    p, div {
        color: #E0E0E0;
    }
    </style>
    """, unsafe_allow_html=True)

# Hero Section with Animated Name
st.markdown('''
    <h1 class="cyber-hero" data-text="AHMER ALI">
        <span style="color: #fff;">AHMER</span> 
        <span class="holographic-text">ALI</span>
    </h1>
''', unsafe_allow_html=True)

st.markdown('<p class="neon-subtitle">Flutter Developer | Python Programmer | Tech Enthusiast</p>', unsafe_allow_html=True)

st.markdown("""
<div class="reveal-text" style="text-align: center; margin: 40px 0; max-width: 700px; margin-left: auto; margin-right: auto;">
    <p style="font-size: 1.3rem; color: #ccd6f6; line-height: 1.8; font-weight: 300;">
    A passionate developer crafting <span style="color: #64ffda; font-weight: 600;">beautiful mobile apps</span> with Flutter and 
    <span style="color: #667eea; font-weight: 600;">powerful solutions</span> with Python. Always eager to learn new technologies 
    and take on challenging projects that push the boundaries of innovation.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Cyber Divider
st.markdown('<div class="cyber-divider"></div>', unsafe_allow_html=True)

# Skills Section
st.markdown('<h2 class="section-3d"><span style="color: #64ffda;">🛠</span> Technical Skills</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.markdown("""
    <div class="glass-card">
        <h3>📱 Flutter Development</h3>
        <ul>
            <li><b>Mobile App Development</b> (Android & iOS)</li>
            <li><b>Firebase Integration</b> (Auth, Firestore, Storage)</li>
            <li><b>REST API Handling</b> & State Management</li>
            <li><b>Responsive UI Design</b> with dark/light themes</li>
            <li><b>Real-time Features</b> implementation</li>
            <li><b>State Management</b> (Provider, Riverpod)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass-card">
        <h3>🐍 Python Programming</h3>
        <ul>
            <li><b>Data Analysis & Visualization</b> with Pandas</li>
            <li><b>Web Scraping & Automation</b> scripts</li>
            <li><b>Machine Learning</b> basics & implementations</li>
            <li><b>API Development</b> & integration</li>
            <li><b>Streamlit Web Apps</b> development</li>
            <li><b>Problem Solving</b> & logical solutions</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="glass-card">
        <h3>🔧 Tools & Technologies</h3>
        <ul>
            <li><b>Frameworks:</b> Flutter, Streamlit, Firebase</li>
            <li><b>Languages:</b> Dart, Python, Java</li>
            <li><b>Tools:</b> GitHub, VS Code, Jupyter, Google Colab</li>
            <li><b>Libraries:</b> Pandas, NumPy, Matplotlib, Seaborn</li>
            <li><b>Database:</b> Firebase Firestore, SQLite</li>
            <li><b>Platforms:</b> Android, Web</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Skills Proficiency
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### <span style='color: #64ffda;'>📊</span> Skill Proficiency", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("**📱 Flutter/Dart**")
    st.progress(0.75)
    st.markdown("**🐍 Python**")
    st.progress(0.70)

with col2:
    st.markdown("**🔥 Firebase**")
    st.progress(0.65)
    st.markdown("**🚀 Streamlit**")
    st.progress(0.70)

with col3:
    st.markdown("**📊 Pandas/NumPy**")
    st.progress(0.68)

with col4:
    st.markdown("**📚 Git/GitHub**")
    st.progress(0.65)

st.markdown('<div class="cyber-divider"></div>', unsafe_allow_html=True)

# Projects Section
st.markdown('<h2 class="section-3d"><span style="color: #667eea;">🚀</span> Featured Projects</h2>', unsafe_allow_html=True)

# Project 1
col1, col2 = st.columns(2, gap="large")

# -------- Project 1: TEQNITEHUB Web App --------
with col1:
    st.markdown("""
    <div class="project-magnetic">
        <h3 style="color: #64ffda;">🌐 TEQNITEHUB Web App</h3>
        <p style="color: #8892b0; font-size: 1.1rem; line-height: 1.7; margin: 20px 0;">
            Modern dark-themed platform for showcasing tech content with futuristic UI design.
        </p>
        <div style="margin: 20px 0;">
            <span class="tech-bubble">Streamlit</span><span class="tech-bubble">Python</span>
            <span class="tech-bubble">Firebase</span><span class="tech-bubble">UI/UX</span>
            <span class="tech-bubble">Responsive</span>
        </div>
        <div style="margin-top: 25px;">
            <h4 style="color: #64ffda; margin-bottom: 15px;">✨ Key Features</h4>
            <ul style="color: #ccd6f6; line-height: 2;">
                <li>🌙 Modern dark theme design</li>
                <li>📱 Fully responsive layout</li>
                <li>🚀 Tech content showcase</li>
                <li>💫 Interactive UI elements</li>
                <li>🔐 Firebase authentication</li>
                <li>⚡ Smooth animations</li>
            </ul>
        </div>
        <a href="https://teqnite.streamlit.app/" target="_blank" style="color:#64ffda; text-decoration:none; font-weight:bold;">🚀 Live Demo</a>
    </div>
    """, unsafe_allow_html=True)

# -------- Project 2: Intelligent Virtual Assistant --------
with col2:
    st.markdown("""
    <div class="project-magnetic">
        <h3 style="color: #667eea;">🤖 Intelligent Virtual Assistant</h3>
        <p style="color: #8892b0; font-size: 1.1rem; line-height: 1.7; margin: 20px 0;">
            AI-powered assistant with predictive analytics and natural language processing capabilities.
        </p>
        <div style="margin: 20px 0;">
            <span class="tech-bubble">Python</span><span class="tech-bubble">Streamlit</span>
            <span class="tech-bubble">NLP</span><span class="tech-bubble">Firebase</span>
            <span class="tech-bubble">Analytics</span>
        </div>
        <div style="margin-top: 25px;">
            <h4 style="color: #667eea; margin-bottom: 15px;">✨ Key Features</h4>
            <ul style="color: #ccd6f6; line-height: 2;">
                <li>🔮 Predictive analytics engine</li>
                <li>🗣️ Natural Language Processing</li>
                <li>📊 Interactive data visualization</li>
                <li>📁 CSV data exploration</li>
                <li>🌐 Wikipedia API integration</li>
                <li>⚡ Real-time responses</li>
            </ul>
        </div>
        <a href="https://pythonchatapp.streamlit.app/" target="_blank" style="color:#667eea; text-decoration:none; font-weight:bold;">🚀 Live Demo</a>
    </div>
    """, unsafe_allow_html=True)

# -------- Second Row --------
col3, col4 = st.columns(2, gap="large")

# -------- Project 3: Chat App --------
with col4:
    st.markdown("""
    <div class="project-magnetic">
        <h3 style="color: #f093fb;">💬 Real-Time Chat Application</h3>
        <p style="color: #8892b0; font-size: 1.1rem; line-height: 1.7; margin: 20px 0;">
            A modern Flutter chat app with real-time messaging, Google authentication, and dark theme UI.
        </p>
        <div style="margin: 20px 0;">
            <span class="tech-bubble">Flutter</span><span class="tech-bubble">Firebase</span>
            <span class="tech-bubble">Dart</span><span class="tech-bubble">Google Auth</span>
            <span class="tech-bubble">Real-time</span>
        </div>
        <div style="margin-top: 25px;">
            <h4 style="color: #f093fb; margin-bottom: 15px;">✨ Key Features</h4>
            <ul style="color: #ccd6f6; line-height: 2;">
                <li>🎯 Real-time messaging with instant updates</li>
                <li>🔐 Secure Google Sign-In integration</li>
                <li>📱 User stories/status sharing</li>
                <li>🌙 Beautiful dark theme UI</li>
                <li>👥 Contact management system</li>
                <li>⚡ Firebase backend integration</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------- Project 4: Stock Tracker --------
with col3:
    st.markdown("""
    <div class="project-magnetic">
        <h3 style="color: #00f2fe;">🔮 Predictive Analytics & Machine Learning</h3>
        <p style="color: #8892b0; font-size: 1.1rem; line-height: 1.7; margin: 20px 0;">
            End-to-end data science project implementing advanced machine learning models 
            for predictive analytics and business intelligence.
        </p>
        <div style="margin: 20px 0;">
            <span class="tech-bubble">Python</span><span class="tech-bubble">Machine Learning</span>
            <span class="tech-bubble">Scikit-learn</span><span class="tech-bubble">Data Visualization</span>
        </div>
        <div style="margin-top: 25px;">
            <h4 style="color: #00f2fe; margin-bottom: 15px;">✨ Key Features</h4>
            <ul style="color: #ccd6f6; line-height: 2;">
                <li>🧠 Advanced ML model development</li>
                <li>📊 Comprehensive data preprocessing pipeline</li>
                <li>📈 Model performance optimization</li>
                <li>🔍 Feature engineering & selection</li>
                <li>📋 Automated model deployment</li>
                <li>📊 Interactive model interpretability</li>
            </ul>
        </div>
        <a href="https://ahmer-ali-datascience.hf.space/" target="_blank" style="color:#667eea; text-decoration:none; font-weight:bold;">🚀 Live Demo</a>
    </div>
    """, unsafe_allow_html=True)
    
st.markdown('<div class="cyber-divider"></div>', unsafe_allow_html=True)

# Experience Section
st.markdown('<h2 class="section-3d"><span style="color: #f093fb;">💼</span> Professional Experience</h2>', unsafe_allow_html=True)

exp_col1, exp_col2 = st.columns(2, gap="large")

with exp_col1:
    st.markdown("""
    <div class="timeline-card">
        <h3><span style='color: #667eea;'>👨‍💻</span> CodeAlpha | Python Programming Intern</h3>
        <p><strong>Feb 2025 - May 2025</strong> | India (Remote)</p>
        <h4>🎯 Key Projects</h4>
        <ul>
            <li><strong>Voice Assistant</strong> with advanced speech recognition</li>
            <li><strong>Stock Portfolio Tracker</strong> with real-time market data</li>
            <li><strong>Interactive Hangman Game</strong> with modern UI/UX</li>
            <li>Completed <strong>4+ complex projects</strong> monthly with tight deadlines</li>
            <li>Implemented <strong>best coding practices</strong> and documentation</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="timeline-card">
        <h3><span style='color: #64ffda;'>👨‍💻</span> Gexton Education | Python Programming Intern</h3>
        <p><strong>June 2025 - July 2025</strong> | Hyderabad, Pakistan</p>
        <h4>🎯 6-Week Intensive Program</h4>
        <ul>
            <li>Developed <strong>Intelligent Virtual Assistant</strong> with predictive analytics</li>
            <li>Created <strong>Attendance Management System</strong></li>
            <li>Built <strong>Automated Quiz Generator</strong> with customizable templates</li>
            <li>Enhanced <strong>debugging and optimization</strong> techniques</li>
            <li>Worked on <strong>real-world business problems</strong> and solutions</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with exp_col2:
    st.markdown("""
    <div class="timeline-card">
        <h3><span style='color: #64ffda;'>👨‍💻</span> Cognifyz | Python Programming Intern</h3>
        <p><strong>Sep 2022 - Apr 2024</strong> | India (Remote)</p>
        <h4>🎯 Key Responsibilities</h4>
        <ul>
            <li>Completed <strong>13+ complex tasks</strong> monthly including web scraping and automation</li>
            <li>Developed <strong>efficient file organization systems</strong> using Python scripts</li>
            <li>Built <strong>robust web scrapers</strong> for data extraction from multiple sources</li>
            <li>Implemented <strong>automation solutions</strong> for repetitive business processes</li>
            <li>Collaborated with team on <strong>project planning and execution</strong></li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
st.markdown('<div class="cyber-divider"></div>', unsafe_allow_html=True)

st.markdown('<h2 class="section-3d"><span style="color: #00f2fe;">📚</span> Courses & Certifications</h2>', unsafe_allow_html=True)

# Create columns for courses
course_col1, course_col2 = st.columns(2, gap="large")

with course_col1:
    # Certified Flutter Development
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #64ffda;">📱 Certified Flutter Development</h3>
        <p style="color: #8892b0; margin: 10px 0;"><strong>SMIT Training Center, Hyderabad, Pakistan</strong></p>
        <div style="margin: 15px 0;">
            <span class="tech-bubble">Flutter</span>
            <span class="tech-bubble">Dart</span>
            <span class="tech-bubble">Mobile Development</span>
            <span class="tech-bubble">Firebase</span>
        </div>
        <ul style="color: #ccd6f6; line-height: 1.8; margin: 15px 0;">
            <li>✅ Completed <strong>20 weekly tasks</strong> with hands-on projects</li>
            <li>✅ Passed <strong>final examination</strong> with high scores</li>
            <li>✅ <strong>6-month intensive program</strong> covering advanced concepts</li>
            <li>✅ Built <strong>real-world mobile applications</strong></li>
        </ul>
        <a href="https://drive.google.com/file/d/1extzD7aI5nVYXtF4f9npOuV8WDcQoIZP/view?usp=drive_link" 
           target="_blank" 
           style="color: #64ffda; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px;">
           📄 View Certificate
        </a>
    </div>
    """, unsafe_allow_html=True)

    # Advanced Python Programming
    st.markdown("""
    <div class="project-magnetic" style="margin-top: 20px;">
        <h3 style="color: #764ba2;">🐍 Advanced Python Programming</h3>
        <p style="color: #8892b0; margin: 10px 0;"><strong>National Vocational Technical Training Commission (NAVTTC), Pakistan</strong></p>
        <div style="margin: 15px 0;">
            <span class="tech-bubble">Advanced Python</span>
            <span class="tech-bubble">Programming</span>
            <span class="tech-bubble">Technical Training</span>
            <span class="tech-bubble">Projects</span>
            <span class="tech-bubble">Certification</span>
        </div>
        <div style="margin: 20px 0;">
            <h4 style="color: #64ffda; margin-bottom: 10px;">🎯 Course Highlights</h4>
            <ul style="color: #ccd6f6; line-height: 1.8;">
                <li>✅ <strong>3-month comprehensive program</strong></li>
                <li>✅ Passed <strong>2 final tests</strong> with high scores</li>
                <li>✅ Completed <strong>complex final project</strong></li>
                <li>✅ Regular <strong>weekly assessments</strong></li>
                <li>✅ Focused on <strong>advanced Python concepts</strong></li>
            </ul>
        </div>
        <a href="https://drive.google.com/file/d/1p_Mqa5yesiVPTFdaX61GGUtt9Ed7WlLy/view?usp=drive_link" 
        target="_blank" 
        style="color: #764ba2; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px;">
        📄 View Certificate
        </a>
    </div>
    """, unsafe_allow_html=True)

with course_col2:
    # Python Development
    # st.markdown("""
    # <div class="glass-card">
    #     <h3 style="color: #f093fb;">🐍 Python Development</h3>
    #     <p style="color: #8892b0; margin: 10px 0;"><strong>PITP, Mehran University of Engineering and Technology, Pakistan</strong></p>
    #     <div style="margin: 15px 0;">
    #         <span class="tech-bubble">Python</span>
    #         <span class="tech-bubble">Development</span>
    #         <span class="tech-bubble">Programming</span>
    #         <span class="tech-bubble">Projects</span>
    #     </div>
    #     <ul style="color: #ccd6f6; line-height: 1.8; margin: 15px 0;">
    #         <li>✅ Completed <strong>final project</strong> with excellent evaluation</li>
    #         <li>✅ Passed <strong>comprehensive final quiz</strong></li>
    #         <li>✅ Successfully delivered <strong>class assignments</strong></li>
    #         <li>✅ <strong>2-month intensive training</strong> program</li>
    #         <li>✅ Focused on <strong>practical Python development</strong> skills</li>
    #     </ul>
    #     <a href="https://drive.google.com/file/d/1pTSzRKAVG9Wk7-GBixgUTFjLd8eT0r9i/view?usp=drive_link" 
    #        target="_blank" 
    #        style="color: #f093fb; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px;">
    #        📄 View Certificate
    #     </a>
    # </div>
    # """, unsafe_allow_html=True)
    
    # Python International Course Certificate
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #667eea;">🌍 Python International Course Certificate</h3>
        <p style="color: #8892b0; margin: 10px 0;"><strong>Certiport</strong></p>
        <div style="margin: 15px 0;">
            <span class="tech-bubble">Python</span>
            <span class="tech-bubble">Programming</span>
            <span class="tech-bubble">International</span>
            <span class="tech-bubble">Certification</span>
        </div>
        <ul style="color: #ccd6f6; line-height: 1.8; margin: 15px 0;">
            <li>✅ <strong>Globally recognized</strong> Python certification</li>
            <li>✅ Validated <strong>programming fundamentals</strong></li>
            <li>✅ Demonstrated <strong>proficiency in Python</strong> concepts</li>
            <li>✅ Enhanced <strong>international career opportunities</strong></li>
        </ul>
        <a href="https://drive.google.com/file/d/1p_Mqa5yesiVPTFdaX61GGUtt9Ed7WlLy/view?usp=drive_link" 
           target="_blank" 
           style="color: #667eea; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px;">
           📄 View Certificate
        </a>
    </div>
    """, unsafe_allow_html=True)

    # Introduction to Data Science
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #00f2fe;">📊 Introduction to Data Science</h3>
        <p style="color: #8892b0; margin: 10px 0;"><strong>PITP, Mehran University of Engineering and Technology, Pakistan</strong></p>
        <div style="margin: 15px 0;">
            <span class="tech-bubble">Data Science</span>
            <span class="tech-bubble">Python</span>
            <span class="tech-bubble">Analysis</span>
            <span class="tech-bubble">Projects</span>
        </div>
        <ul style="color: #ccd6f6; line-height: 1.8; margin: 15px 0;">
            <li>✅ Completed <strong>7 weekly projects</strong> with practical applications</li>
            <li>✅ Delivered <strong>3 comprehensive class assignments</strong></li>
            <li>✅ Passed <strong>final project and quiz</strong> successfully</li>
            <li>✅ <strong>2-month program</strong> covering data science fundamentals</li>
            <li>✅ Gained <strong>hands-on experience</strong> with real datasets</li>
        </ul>
        <a href="https://drive.google.com/file/d/1OTyPM1MQg-r_mb2TeemTX45EML0jBqZk/view?usp=drive_link" 
           target="_blank" 
           style="color: #00f2fe; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px;">
           📄 View Certificate
        </a>
    </div>
    """, unsafe_allow_html=True)


st.markdown('<div class="cyber-divider"></div>', unsafe_allow_html=True)

# Contact Section
st.markdown('<h2 class="section-3d"><span style="color: #64ffda;">📞</span> Let\'s Connect</h2>', unsafe_allow_html=True)

contact_col1, contact_col2, contact_col3, contact_col4 = st.columns(4, gap="medium")

with contact_col1:
    st.markdown("<div class='icon-glow' style='font-size: 3rem;'>📱</div>", unsafe_allow_html=True)
    st.markdown("### Phone")
    st.markdown("**+92 (315) 2661772**")

with contact_col2:
    st.markdown("<div class='icon-glow' style='font-size: 3rem;'>📧</div>", unsafe_allow_html=True)
    st.markdown("### Email")
    st.markdown("**ahmeralishoukat.work@gmail.com**")

with contact_col3:
    st.markdown("<div class='icon-glow' style='font-size: 3rem;'>💼</div>", unsafe_allow_html=True)
    st.markdown("### GitHub")
    st.markdown("**[github.com/Ahmer109](https://github.com/Ahmer109)**")

with contact_col4:
    st.markdown("<div class='icon-glow' style='font-size: 3rem;'>🔗</div>", unsafe_allow_html=True)
    st.markdown("### LinkedIn")
    st.markdown("**[Ahmer Ali](https://www.linkedin.com/in/ahmer-ali-3933a4309)**")