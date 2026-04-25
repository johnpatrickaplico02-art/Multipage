import streamlit as st
import base64

# Page configuration
st.set_page_config(
    page_title="Projects | Ronnie Bartolay",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return None

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700;800;900&family=Inter:wght@300;400;500;600;700;800&display=swap');

    * { font-family: 'Inter', sans-serif; box-sizing: border-box; }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp header [data-testid="stDecoration"] {display: none;}

    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
    }

    .main .block-container {
        padding-top: 2.5rem;
        padding-bottom: 3rem;
        max-width: 100%;
    }
    .main {
        background: linear-gradient(160deg, #F8FAFC 0%, #F0F4FF 30%, #E8FFF4 60%, #F8FAFC 100%);
        min-height: 100vh;
    }

    /* ── Floating Decorations ── */
    .decoration {
        position: fixed; border-radius: 50%; filter: blur(90px); opacity: 0.25;
        z-index: 0; pointer-events: none; animation: floatDeco 10s ease-in-out infinite;
    }
    .decoration-1 {
        background: radial-gradient(circle, #7C6BC4, #5B4FA0);
        width: 400px; height: 400px; top: 3%; right: 2%; animation-delay: 0s;
    }
    .decoration-2 {
        background: radial-gradient(circle, #34D399, #059669);
        width: 350px; height: 350px; bottom: 5%; left: 2%; animation-delay: -5s;
    }
    .decoration-3 {
        background: radial-gradient(circle, #60A5FA, #3B82F6);
        width: 250px; height: 250px; top: 45%; left: 25%;
        animation-delay: -2.5s; opacity: 0.15;
    }
    @keyframes floatDeco {
        0%, 100% { transform: translateY(0px) scale(1); }
        50%       { transform: translateY(-25px) scale(1.04); }
    }

    /* ── Page Title ── */
    .page-title-wrapper {
        text-align: center; padding: 2.5rem 1rem 1.25rem;
        animation: fadeInDown 0.9s ease forwards;
    }
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-30px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    .page-eyebrow {
        font-size: 1.1rem; color: #5B4FA0; text-transform: uppercase;
        letter-spacing: 5px; font-weight: 700; display: flex;
        align-items: center; justify-content: center;
        gap: 0.85rem; margin-bottom: 0.6rem;
    }
    .page-eyebrow::before, .page-eyebrow::after {
        content: ''; width: 50px; height: 3px;
        background: linear-gradient(90deg, #5B4FA0, #059669); border-radius: 3px;
    }
    .page-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(3.2rem, 6vw, 5.5rem);
        font-weight: 900; margin: 0 0 0.6rem;
        background: linear-gradient(135deg, #1E1B4B 0%, #3730A3 40%, #065F46 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text; line-height: 1.05;
    }
    .page-subtitle {
        color: #334155; font-size: 1.2rem;
        font-weight: 500; margin: 0.25rem 0 0.85rem;
    }
    .page-title-line {
        display: block; width: 90px; height: 5px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 5px; margin: 0 auto 2.75rem;
    }

    /* ── Category Header ── */
    .category-section {
        margin-bottom: 1rem; animation: slideUp 0.9s ease forwards;
        opacity: 0; animation-fill-mode: forwards;
    }
    .category-section:nth-child(1) { animation-delay: 0.1s; }
    .category-section:nth-child(2) { animation-delay: 0.25s; }
    .category-section:nth-child(3) { animation-delay: 0.4s; }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .category-header {
        display: flex; align-items: center; gap: 1.1rem;
        margin-bottom: 1.75rem; padding: 1.25rem 1.75rem;
        background: rgba(255, 255, 255, 0.88); border-radius: 22px;
        border-left: 5px solid #5B4FA0; backdrop-filter: blur(15px);
        box-shadow: 0 6px 25px rgba(30, 27, 75, 0.09);
        border-top: 1px solid rgba(255, 255, 255, 0.95);
    }
    .category-icon {
        width: 58px; height: 58px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 18px; display: flex; align-items: center;
        justify-content: center; color: white; flex-shrink: 0;
        box-shadow: 0 6px 18px rgba(91, 79, 160, 0.4);
    }
    .category-title {
        font-family: 'Playfair Display', serif; font-size: 1.85rem;
        color: #1E1B4B; margin: 0; font-weight: 800;
    }
    .category-count {
        font-size: 0.9rem; color: #5B4FA0;
        background: rgba(91, 79, 160, 0.1);
        padding: 0.4rem 1.1rem; border-radius: 50px; margin-left: auto;
        font-weight: 700; border: 1.5px solid rgba(91, 79, 160, 0.25);
        white-space: nowrap;
    }

    /* ── Filter Buttons ── */
    .filter-container {
        display: flex; justify-content: center; gap: 0.85rem;
        margin-bottom: 2.75rem; flex-wrap: wrap;
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-delay: 0.2s; animation-fill-mode: forwards;
    }
    .filter-btn {
        padding: 0.7rem 1.5rem;
        background: rgba(255, 255, 255, 0.88);
        border: 1.5px solid rgba(91, 79, 160, 0.25);
        border-radius: 50px; color: #1E1B4B;
        font-size: 0.95rem; font-weight: 600;
        cursor: pointer; transition: all 0.3s ease;
        backdrop-filter: blur(12px);
    }
    .filter-btn:hover, .filter-btn.active {
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white; border-color: transparent;
        box-shadow: 0 6px 20px rgba(91, 79, 160, 0.35);
        transform: translateY(-2px);
    }

    /* ── Project Cards ── */
    .project-card {
        background: rgba(255, 255, 255, 0.92); border-radius: 24px;
        overflow: hidden; box-shadow: 0 8px 30px rgba(30, 27, 75, 0.1);
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        transition: all 0.4s ease; position: relative;
        backdrop-filter: blur(15px);
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-fill-mode: forwards;
        width: 100%; height: 100%;
        min-height: 540px;
        display: flex;
        flex-direction: column;
    }
    .project-card:nth-child(1) { animation-delay: 0.15s; }
    .project-card:nth-child(2) { animation-delay: 0.25s; }
    .project-card:nth-child(3) { animation-delay: 0.35s; }
    .project-card:nth-child(4) { animation-delay: 0.45s; }
    .project-card:nth-child(5) { animation-delay: 0.55s; }

    .project-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 24px 24px 0 0; z-index: 2;
    }
    .project-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 26px 60px rgba(30, 27, 75, 0.18);
        border-color: rgba(91, 79, 160, 0.3);
    }

    /* Project Header */
    .project-header {
        height: 190px; display: flex; align-items: center;
        justify-content: center; position: relative; overflow: hidden;
        flex-shrink: 0;
    }
    .project-header::after {
        content: ''; position: absolute; top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent,
                    rgba(255, 255, 255, 0.15), transparent);
        transition: left 0.6s ease; z-index: 1; pointer-events: none;
    }
    .project-card:hover .project-header::after { left: 100%; }

    .project-icon-large {
        width: 78px; height: 78px;
        background: rgba(255, 255, 255, 0.25);
        border-radius: 22px; display: flex; align-items: center;
        justify-content: center; position: relative; z-index: 1;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
        transition: transform 0.3s ease; color: white;
        flex-shrink: 0; backdrop-filter: blur(10px);
        border: 2px solid rgba(255, 255, 255, 0.3);
    }
    .project-card:hover .project-icon-large {
        transform: scale(1.1) rotate(3deg);
    }

    /* Project Content */
    .project-content {
        padding: 1.5rem 1.75rem 1.75rem;
        position: relative; z-index: 1;
        flex-grow: 1; display: flex;
        flex-direction: column; min-height: 0;
    }
    .project-title {
        font-family: 'Playfair Display', serif;
        font-weight: 800; color: #1E1B4B;
        font-size: 1.35rem; margin: 0 0 0.5rem; line-height: 1.2;
    }
    .project-desc {
        color: #334155; font-size: 1rem;
        line-height: 1.85; margin: 0 0 1.25rem;
        flex-grow: 1; font-weight: 400;
    }

    /* Tech Stack Tags */
    .tech-stack { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-bottom: 1.25rem; }
    .tech-tag {
        padding: 0.5rem 1.1rem;
        background: rgba(91, 79, 160, 0.08);
        color: #1E1B4B; border-radius: 50px;
        font-size: 0.88rem; font-weight: 600;
        border: 1.5px solid rgba(91, 79, 160, 0.2);
        transition: all 0.3s ease;
    }
    .tech-tag:hover {
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white; border-color: transparent;
        transform: translateY(-2px);
    }

    /* Project Stats */
    .project-stats {
        display: flex; gap: 1.25rem; padding-top: 1.1rem;
        border-top: 1.5px solid rgba(91, 79, 160, 0.1);
        margin-top: auto;
    }
    .project-stat {
        display: flex; align-items: center; gap: 0.45rem;
        font-size: 0.9rem; color: #475569; font-weight: 600;
    }

    /* Project Links */
    .project-links { display: flex; gap: 0.85rem; margin-top: 1.1rem; }
    .project-link {
        display: inline-flex; align-items: center; gap: 0.5rem;
        padding: 0.65rem 1.25rem; border-radius: 50px;
        font-size: 0.9rem; text-decoration: none;
        transition: all 0.3s ease; font-weight: 700;
    }
    .project-link.primary {
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white; box-shadow: 0 4px 18px rgba(91, 79, 160, 0.4);
    }
    .project-link.secondary {
        background: rgba(91, 79, 160, 0.08); color: #1E1B4B;
        border: 1.5px solid rgba(91, 79, 160, 0.22);
    }
    .project-link:hover { transform: translateY(-3px); text-decoration: none; }
    .project-link.primary:hover {
        box-shadow: 0 8px 28px rgba(91, 79, 160, 0.55);
        color: white;
    }
    .project-link.secondary:hover {
        background: rgba(91, 79, 160, 0.15);
        border-color: #5B4FA0; color: #1E1B4B;
    }

    /* ── Stats Row ── */
    .stats-row {
        display: grid; grid-template-columns: repeat(4, 1fr);
        gap: 1.25rem; margin: 3rem 0;
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-delay: 0.3s; animation-fill-mode: forwards;
    }
    .stat-box {
        background: rgba(255, 255, 255, 0.88); padding: 1.75rem 1rem;
        border-radius: 22px; text-align: center;
        border: 1.5px solid rgba(91, 79, 160, 0.15);
        transition: all 0.4s ease; position: relative;
        overflow: hidden; backdrop-filter: blur(15px);
        box-shadow: 0 4px 20px rgba(30, 27, 75, 0.07);
    }
    .stat-box::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 22px 22px 0 0;
    }
    .stat-box:hover {
        transform: translateY(-8px);
        box-shadow: 0 20px 50px rgba(30, 27, 75, 0.15);
        border-color: rgba(91, 79, 160, 0.35);
    }
    .stat-box-number {
        font-family: 'Playfair Display', serif; font-size: 2.6rem;
        font-weight: 800; margin-bottom: 0.35rem;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .stat-box-label {
        color: #475569; font-size: 0.9rem;
        font-weight: 600; text-transform: uppercase; letter-spacing: 1.5px;
    }

    /* ── CTA Section ── */
    .cta-section {
        text-align: center; margin-top: 3.5rem; padding: 2.5rem;
        background: rgba(255, 255, 255, 0.88); border-radius: 24px;
        border: 1.5px solid rgba(91, 79, 160, 0.15);
        backdrop-filter: blur(15px); position: relative; overflow: hidden;
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-delay: 0.45s; animation-fill-mode: forwards;
        box-shadow: 0 6px 30px rgba(30, 27, 75, 0.08);
    }
    .cta-section::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 24px 24px 0 0;
    }
    .cta-section h3 {
        font-family: 'Playfair Display', serif; color: #1E1B4B;
        margin-bottom: 0.6rem; font-weight: 800; font-size: 1.85rem;
    }
    .cta-section p {
        color: #334155; margin-bottom: 1.75rem;
        font-size: 1.1rem; line-height: 1.8; font-weight: 400;
    }
    .cta-button {
        display: inline-flex; align-items: center; gap: 0.6rem;
        padding: 1.1rem 2.2rem;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white !important; text-decoration: none; border-radius: 50px;
        font-weight: 700; font-size: 1.05rem; transition: all 0.3s ease;
        box-shadow: 0 6px 25px rgba(91, 79, 160, 0.45);
        position: relative; overflow: hidden;
    }
    .cta-button::before {
        content: ''; position: absolute; top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent,
                    rgba(255, 255, 255, 0.2), transparent);
        transition: left 0.5s ease;
    }
    .cta-button:hover::before { left: 100%; }
    .cta-button:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 40px rgba(91, 79, 160, 0.6);
        color: white; text-decoration: none;
    }

    /* ── Section Divider ── */
    .section-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent,
                    rgba(91, 79, 160, 0.2), transparent);
        margin: 3.5rem 0;
    }

    /* ── Marquee ── */
    .marquee-wrapper {
        overflow: hidden; margin-top: 3.5rem; padding: 1.25rem 0;
        border-top: 2px solid rgba(91, 79, 160, 0.12);
        border-bottom: 2px solid rgba(91, 79, 160, 0.12);
        background: rgba(255, 255, 255, 0.4); backdrop-filter: blur(10px);
    }
    .marquee-track {
        display: flex; gap: 3.5rem;
        animation: marquee 22s linear infinite; white-space: nowrap;
    }
    .marquee-item {
        font-size: 1rem; color: #1E1B4B; font-weight: 600;
        letter-spacing: 2.5px; text-transform: uppercase;
        display: flex; align-items: center; gap: 0.85rem; flex-shrink: 0;
    }
    .marquee-dot {
        width: 8px; height: 8px; border-radius: 50%;
        background: linear-gradient(135deg, #5B4FA0, #059669); flex-shrink: 0;
    }
    @keyframes marquee {
        from { transform: translateX(0); }
        to   { transform: translateX(-50%); }
    }

    /* ── Responsive ── */
    .stColumns {
        display: flex !important;
        flex-wrap: nowrap !important;
    }
    .stColumns > div {
        flex: 1 !important;
        min-width: 0 !important;
        display: flex !important;
        flex-direction: column !important;
    }

    @media (max-width: 1023px) and (min-width: 768px) {
        .project-header { height: 170px; }
        .project-card { min-height: 500px; }
        .stats-row { grid-template-columns: repeat(2, 1fr); }
        .category-title { font-size: 1.6rem; }
        .stColumns { flex-wrap: wrap !important; }
    }
    @media (max-width: 767px) {
        .project-header { height: 180px; }
        .project-card { min-height: 460px; }
        .page-title { font-size: 2.8rem; }
        .category-title { font-size: 1.5rem; }
        .stats-row { grid-template-columns: repeat(2, 1fr); }
        .stColumns > div {
            margin: 0 !important;
            margin-bottom: 1.5rem !important;
        }
    }
    @media (max-width: 599px) and (min-width: 480px) {
        .project-header { height: 165px; }
        .project-card { min-height: 430px; }
        .page-title { font-size: 2.4rem; }
        .category-title { font-size: 1.35rem; }
        .project-content { padding: 1.25rem; }
        .project-title { font-size: 1.2rem; }
        .project-desc { font-size: 0.95rem; }
    }
    @media (max-width: 479px) and (min-width: 320px) {
        .project-header { height: 155px; }
        .project-card { min-height: 410px; }
        .project-icon-large { width: 65px; height: 65px; }
        .page-title { font-size: 2rem; }
        .page-subtitle { font-size: 1.05rem; }
        .category-header { padding: 1rem 1.1rem; gap: 0.8rem; }
        .category-icon { width: 48px; height: 48px; }
        .category-title { font-size: 1.2rem; }
        .category-count { font-size: 0.82rem; padding: 0.3rem 0.8rem; }
        .project-title { font-size: 1.1rem; }
        .project-desc { font-size: 0.92rem; }
        .project-content { padding: 1.1rem; }
        .tech-tag { padding: 0.4rem 0.9rem; font-size: 0.82rem; }
        .stats-row { grid-template-columns: 1fr; gap: 0.85rem; }
        .stat-box { padding: 1.4rem 1rem; }
        .stat-box-number { font-size: 2.2rem; }
        .filter-btn { padding: 0.6rem 1.1rem; font-size: 0.88rem; }
        .cta-section { padding: 1.75rem 1.25rem; }
        .cta-section h3 { font-size: 1.5rem; }
    }
    @media (max-width: 319px) {
        .project-header { height: 145px; }
        .project-card { min-height: 390px; }
        .page-title { font-size: 1.8rem; }
        .category-title { font-size: 1.1rem; }
        .project-icon-large { width: 58px; height: 58px; }
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────────────────────────
st.sidebar.markdown("""
<div style="text-align: center; padding: 1.75rem 0;
            border-bottom: 2px solid rgba(91,79,160,0.15); margin-bottom: 1.25rem;">
    <div style="width:65px; height:65px; border-radius:50%;
                background: linear-gradient(135deg, #5B4FA0, #059669);
                display:flex; align-items:center; justify-content:center;
                margin: 0 auto 0.85rem;
                box-shadow: 0 6px 20px rgba(91,79,160,0.4);
                box-shadow: 0 6px 20px rgba(91,79,160,0.4);">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="white" stroke="none">
            <path d="M12 2L13.5 9.5L21 12L13.5 14.5L12 22L10.5 14.5L3 12L10.5 9.5L12 2Z"/>
        </svg>
    </div>
    <h3 style="font-family:'Playfair Display',serif; color:#1E1B4B;
               margin:0 0 0.3rem; font-size:1.35rem; font-weight:700;">
        Ronnie Bartolay</h3>
    <p style="color:#5B4FA0; margin:0; font-size:0.9rem;
              letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">
        CS Student</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="display:flex; justify-content:center; gap:0.85rem; padding:0.85rem 0;">
    <a href="#" style="width:42px; height:42px;
                       background:linear-gradient(135deg,#5B4FA0,#3730A3);
                       border-radius:14px; display:flex; align-items:center;
                       justify-content:center; color:white; text-decoration:none;
                       box-shadow:0 4px 15px rgba(91,79,160,0.4);
                       transition:transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" stroke-width="2">
            <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61
                     c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77
                     5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0
                     C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77
                     a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7
                     A3.37 3.37 0 0 0 9 18.13V22"></path>
        </svg>
    </a>
    <a href="#" style="width:42px; height:42px;
                       background:linear-gradient(135deg,#0369A1,#0284C7);
                       border-radius:14px; display:flex; align-items:center;
                       justify-content:center; color:white; text-decoration:none;
                       box-shadow:0 4px 15px rgba(3,105,161,0.4);
                       transition:transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" stroke-width="2">
            <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2
                     2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
            <rect x="2" y="9" width="4" height="12"></rect>
            <circle cx="4" cy="4" r="2"></circle>
        </svg>
    </a>
    <a href="https://www.facebook.com/bar.bridge.461292" style="width:42px; height:42px;
                       background:linear-gradient(135deg,#1877F2,#0D5CB6);
                       border-radius:14px; display:flex; align-items:center;
                       justify-content:center; color:white; text-decoration:none;
                       box-shadow:0 4px 15px rgba(24,119,242,0.4);
                       transition:transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" stroke-width="2">
            <path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path>
        </svg>
    </a>
    <a href="#" style="width:42px; height:42px;
                       background:linear-gradient(135deg,#059669,#047857);
                       border-radius:14px; display:flex; align-items:center;
                       justify-content:center; color:white; text-decoration:none;
                       box-shadow:0 4px 15px rgba(5,150,105,0.4);
                       transition:transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" stroke-width="2">
            <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
            <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
            <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
        </svg>
    </a>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="margin-top:1.25rem; padding:1.15rem;
            background:linear-gradient(135deg,rgba(91,79,160,0.08),
            rgba(5,150,105,0.08));
            border-radius:16px; border:1.5px solid rgba(91,79,160,0.2);">
    <p style="color:#1E1B4B; font-size:0.9rem; margin:0;
              text-align:center; font-weight:600;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none"
             stroke="#5B4FA0" stroke-width="2.5"
             style="vertical-align:middle; margin-right:8px;">
            <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
            <circle cx="12" cy="10" r="3"></circle>
        </svg>
        Burias, Masbate, Philippines
    </p>
</div>
""", unsafe_allow_html=True)

# ── Decorations ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="decoration decoration-1"></div>
<div class="decoration decoration-2"></div>
<div class="decoration decoration-3"></div>
""", unsafe_allow_html=True)

# ── Page Title ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-title-wrapper">
    <p class="page-eyebrow">Portfolio</p>
    <h1 class="page-title">My Projects</h1>
    <p class="page-subtitle">Creative solutions built with code and passion</p>
    <span class="page-title-line"></span>
</div>
""", unsafe_allow_html=True)

# ── Category Header ────────────────────────────────────────────────────────────
st.markdown("""
<div class="category-section">
    <div class="category-header">
        <div class="category-icon">
            <svg width="30" height="30" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z">
                </path>
                <polyline points="14 2 14 8 20 8"></polyline>
                <line x1="16" y1="13" x2="8" y2="13"></line>
                <line x1="16" y1="17" x2="8" y2="17"></line>
                <polyline points="10 9 9 9 8 9"></polyline>
            </svg>
        </div>
        <h2 class="category-title">Featured Projects</h2>
        <span class="category-count">5 Projects</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Filter Buttons ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="filter-container">
    <span class="filter-btn active">All</span>
    <span class="filter-btn">Web</span>
    <span class="filter-btn">Desktop</span>
    <span class="filter-btn">Data</span>
    <span class="filter-btn">API</span>
</div>
""", unsafe_allow_html=True)

# ── Projects Data ──────────────────────────────────────────────────────────────
projects = [
    {
        "title": "Portfolio Website",
        "desc": "A responsive personal portfolio website built with Streamlit, featuring smooth animations and a clean design aesthetic with strong visual hierarchy.",
        "tech": ["Python", "Streamlit", "CSS", "HTML"],
        "stats": {"stars": "12", "forks": "3"},
        "gradient": "linear-gradient(135deg, #3730A3 0%, #059669 100%)",
        "icon": """<svg width="34" height="34" viewBox="0 0 24 24" fill="none"
                       stroke="white" stroke-width="2.5">
                    <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                    <line x1="3" y1="9" x2="21" y2="9"></line>
                    <line x1="9" y1="21" x2="9" y2="9"></line>
                   </svg>""",
    },
    {
        "title": "Task Manager App",
        "desc": "A productivity application for organizing daily tasks with reminders, categories, and progress tracking features for better workflow management.",
        "tech": ["Python", "SQLite", "Tkinter"],
        "stats": {"stars": "8", "forks": "2"},
        "gradient": "linear-gradient(135deg, #0369A1 0%, #3730A3 100%)",
        "icon": """<svg width="34" height="34" viewBox="0 0 24 24" fill="none"
                       stroke="white" stroke-width="2.5">
                    <path d="M9 11l3 3L22 4"></path>
                    <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5
                             a2 2 0 0 1 2-2h11"></path>
                   </svg>""",
    },
    {
        "title": "Student Database System",
        "desc": "A comprehensive database management system for educational institutions to handle student records, grades, and enrollment efficiently.",
        "tech": ["Java", "MySQL", "JDBC"],
        "stats": {"stars": "15", "forks": "4"},
        "gradient": "linear-gradient(135deg, #5B4FA0 0%, #0369A1 100%)",
        "icon": """<svg width="34" height="34" viewBox="0 0 24 24" fill="none"
                       stroke="white" stroke-width="2.5">
                    <ellipse cx="12" cy="5" rx="9" ry="3"></ellipse>
                    <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path>
                    <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path>
                   </svg>""",
    },
    {
        "title": "Weather Dashboard",
        "desc": "Real-time weather monitoring dashboard that fetches data from public APIs and displays forecasts with interactive charts and location search.",
        "tech": ["Python", "API", "Chart.js", "Flask"],
        "stats": {"stars": "10", "forks": "3"},
        "gradient": "linear-gradient(135deg, #059669 0%, #0369A1 100%)",
        "icon": """<svg width="34" height="34" viewBox="0 0 24 24" fill="none"
                       stroke="white" stroke-width="2.5">
                    <path d="M17.5 19c0-1.7-1.3-3-3-3c-1.1 0-2.1.6-2.6 1.5
                             c-.4-.3-.9-.5-1.4-.5c-1.4 0-2.5 1.1-2.5 2.5
                             s1.1 2.5 2.5 2.5h7c.8 0 1.5-.7 1.5-1.5
                             c0-.7-.5-1.3-1.2-1.5z"></path>
                    <path d="M17.5 9a5 5 0 0 0-5-5c-2.2 0-4 1.4-4.7 3.3
                             C7.3 7.1 7 7 6.5 7a3.5 3.5 0 0 0 0 7h1"></path>
                   </svg>""",
    },
    {
        "title": "Data Analysis Tool",
        "desc": "A Python-based tool for analyzing and visualizing datasets with support for multiple file formats, statistical summaries, and export options.",
        "tech": ["Python", "Pandas", "Matplotlib", "NumPy"],
        "stats": {"stars": "20", "forks": "6"},
        "gradient": "linear-gradient(135deg, #047857 0%, #5B4FA0 100%)",
        "icon": """<svg width="34" height="34" viewBox="0 0 24 24" fill="none"
                       stroke="white" stroke-width="2.5">
                    <line x1="18" y1="20" x2="18" y2="10"></line>
                    <line x1="12" y1="20" x2="12" y2="4"></line>
                    <line x1="6"  y1="20" x2="6"  y2="14"></line>
                   </svg>""",
    }
]

# ── Render Projects ────────────────────────────────────────────────────────────
cols = st.columns(3, gap="medium")

for idx, project in enumerate(projects):
    col = cols[idx % 3]
    tech_tags = "".join([
        f'<span class="tech-tag">{tech}</span>'
        for tech in project["tech"]
    ])

    with col:
        st.markdown(f"""
        <div class="project-card">
            <div class="project-header"
                 style="background: {project['gradient']};">
                <div class="project-icon-large">
                    {project['icon']}
                </div>
            </div>
            <div class="project-content">
                <p class="project-title">{project['title']}</p>
                <p class="project-desc">{project['desc']}</p>
                <div class="tech-stack">
                    {tech_tags}
                </div>
                <div class="project-stats">
                    <span class="project-stat">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none"
                             stroke="currentColor" stroke-width="2.5">
                            <polygon points="12 2 15.09 8.26 22 9.27 17 14.14
                                             18.18 21.02 12 17.77 5.82 21.02
                                             7 14.14 2 9.27 8.91 8.26 12 2">
                            </polygon>
                        </svg>
                        {project['stats']['stars']} Stars
                    </span>
                    <span class="project-stat">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none"
                             stroke="currentColor" stroke-width="2.5">
                            <circle cx="12" cy="18" r="3"></circle>
                            <circle cx="6"  cy="6"  r="3"></circle>
                            <circle cx="18" cy="6"  r="3"></circle>
                            <path d="M6 9v3a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3V9">
                            </path>
                            <path d="M12 15V9"></path>
                        </svg>
                        {project['stats']['forks']} Forks
                    </span>
                </div>
                <div class="project-links">
                    <a href="#" class="project-link primary">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none"
                             stroke="currentColor" stroke-width="2.5">
                            <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8
                                     a2 2 0 0 1 2-2h6"></path>
                            <polyline points="15 3 21 3 21 9"></polyline>
                            <line x1="10" y1="14" x2="21" y2="3"></line>
                        </svg>
                        View Project
                    </a>
                    <a href="#" class="project-link secondary">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none"
                             stroke="currentColor" stroke-width="2.5">
                            <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87
                                     a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54
                                     6.44-7A5.44 5.44 0 0 0 20 4.77
                                     5.07 5.07 0 0 0 19.91 1S18.73.65 16
                                     2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1
                                     5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44
                                     0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7
                                     A3.37 3.37 0 0 0 9 18.13V22"></path>
                        </svg>
                        Source Code
                    </a>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ── Stats Row ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stats-row">
    <div class="stat-box">
        <div class="stat-box-number">5+</div>
        <div class="stat-box-label">Projects</div>
    </div>
    <div class="stat-box">
        <div class="stat-box-number">50+</div>
        <div class="stat-box-label">Commits</div>
    </div>
    <div class="stat-box">
        <div class="stat-box-number">5+</div>
        <div class="stat-box-label">Technologies</div>
    </div>
    <div class="stat-box">
        <div class="stat-box-number">100%</div>
        <div class="stat-box-label">Passion</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── CTA Section ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="cta-section">
    <h3>Have a Project in Mind?</h3>
    <p>I am always excited to collaborate on new ideas and bring creative
       solutions to life. Let us build something amazing together.</p>
       <a href="/5_Contact" target="_self" class="cta-button">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" stroke-width="2.5">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4
                     c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
            <polyline points="22,6 12,13 2,6"></polyline>
        </svg>
        Get in Touch
    </a>
</div>
""", unsafe_allow_html=True)

# ── Marquee ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="marquee-wrapper">
    <div class="marquee-track">
        <span class="marquee-item"><span class="marquee-dot"></span>Python</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Streamlit</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Web Dev</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Data Science</span>
        <span class="marquee-item"><span class="marquee-dot"></span>API Integration</span>
        <span class="marquee-item"><span class="marquee-dot"></span>UI/UX Design</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Python</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Streamlit</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Web Dev</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Data Science</span>
        <span class="marquee-item"><span class="marquee-dot"></span>API Integration</span>
        <span class="marquee-item"><span class="marquee-dot"></span>UI/UX Design</span>
    </div>
</div>
""", unsafe_allow_html=True)