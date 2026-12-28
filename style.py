"""Custom theme (CSS and animated background) for the Streamlit dashboard."""
import streamlit as st


def apply_style():
    st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background: linear-gradient(125deg, #fff1f5 0%, #eef2ff 28%, #ecfeff 58%, #fef9c3 85%, #fae8ff 100%);
        background-size: 320% 320%;
        animation: bgShift 18s ease infinite;
        color: #0f172a;
    }

    @keyframes bgShift {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .ambient-bg {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    .orb {
        position: absolute;
        border-radius: 50%;
        filter: blur(75px);
        opacity: 0.55;
        animation: floatOrb 14s ease-in-out infinite alternate;
    }
    .orb-1 {
        width: 360px; height: 360px;
        background: radial-gradient(circle, #a855f7, #ec4899);
        top: -80px; left: -60px;
    }
    .orb-2 {
        width: 400px; height: 400px;
        background: radial-gradient(circle, #06b6d4, #3b82f6);
        bottom: -110px; right: -70px;
        animation-delay: -5s;
    }
    .orb-3 {
        width: 280px; height: 280px;
        background: radial-gradient(circle, #f59e0b, #10b981);
        top: 42%; left: 48%;
        animation-delay: -9s;
    }

    @keyframes floatOrb {
        0%   { transform: translate(0px, 0px) scale(1); }
        50%  { transform: translate(35px, -28px) scale(1.08); }
        100% { transform: translate(-25px, 25px) scale(0.96); }
    }

    .block-container {
        position: relative;
        z-index: 2;
        padding-top: 1.5rem;
    }

    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.72) !important;
        backdrop-filter: blur(16px);
        border-right: 1px solid rgba(255, 255, 255, 0.8);
    }

    .hero-banner {
        background: linear-gradient(120deg, #4f46e5 0%, #9333ea 48%, #ec4899 100%);
        background-size: 200% 200%;
        animation: heroFlow 9s ease infinite;
        padding: 1.7rem 2.2rem;
        border-radius: 22px;
        color: #ffffff;
        box-shadow: 0 18px 40px -12px rgba(99, 102, 241, 0.45);
        margin-bottom: 1.4rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .hero-banner:hover {
        transform: translateY(-3px);
        box-shadow: 0 24px 48px -12px rgba(236, 72, 153, 0.5);
    }
    @keyframes heroFlow {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .glass-box, [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.78) !important;
        backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.9) !important;
        border-radius: 18px !important;
        padding: 1rem 1.2rem !important;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06) !important;
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease !important;
    }
    .glass-box:hover, [data-testid="stMetric"]:hover {
        transform: translateY(-4px) scale(1.01) !important;
        border-color: rgba(168, 85, 247, 0.65) !important;
        box-shadow: 0 16px 32px rgba(139, 92, 246, 0.18) !important;
    }

    .grade-showcase {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 55%, #831843 100%);
        color: #ffffff;
        border-radius: 22px;
        padding: 1.6rem;
        text-align: center;
        box-shadow: 0 14px 32px rgba(79, 70, 229, 0.28);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .grade-showcase:hover {
        transform: translateY(-4px) scale(1.015);
        box-shadow: 0 22px 42px rgba(236, 72, 153, 0.35);
    }
    .grade-big {
        font-size: 3.1rem;
        font-weight: 800;
        line-height: 1.15;
        background: linear-gradient(90deg, #67e8f9, #f472b6, #fde047);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.25rem 0;
    }

    button[data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.65);
        border-radius: 12px 12px 0 0;
        margin-right: 6px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    button[data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.95);
        color: #7c3aed;
    }
</style>

<div class="ambient-bg">
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <div class="orb orb-3"></div>
</div>
""", unsafe_allow_html=True)
