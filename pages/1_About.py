import streamlit as st
import base64

# Page configuration
st.set_page_config(
    page_title="About | Ronnie Bartolay",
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

img_base64 = get_base64_image("assets/profile/profile.png")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700;800;900&family=Inter:wght@300;400;500;600;700;800&display=swap');

    * {
        font-family: 'Inter', sans-serif;
        box-sizing: border-box;
    }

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
        position: fixed;
        border-radius: 50%;
        filter: blur(90px);
        opacity: 0.25;
        z-index: 0;
        pointer-events: none;
        animation: floatDeco 10s ease-in-out infinite;
    }
    .decoration-1 {
        background: radial-gradient(circle, #7C6BC4, #5B4FA0);
        width: 400px; height: 400px;
        top: 3%; right: 2%;
        animation-delay: 0s;
    }
    .decoration-2 {
        background: radial-gradient(circle, #34D399, #059669);
        width: 350px; height: 350px;
        bottom: 5%; left: 2%;
        animation-delay: -5s;
    }
    .decoration-3 {
        background: radial-gradient(circle, #60A5FA, #3B82F6);
        width: 250px; height: 250px;
        top: 45%; left: 25%;
        animation-delay: -2.5s;
        opacity: 0.15;
    }
    @keyframes floatDeco {
        0%, 100% { transform: translateY(0px) scale(1); }
        50%       { transform: translateY(-25px) scale(1.04); }
    }

    /* ── Page Title ── */
    .page-title-wrapper {
        text-align: center;
        padding: 2.5rem 1rem 1.25rem;
        animation: fadeInDown 0.9s ease forwards;
    }
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-30px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .page-eyebrow {
        font-size: 1.1rem;
        color: #5B4FA0;
        text-transform: uppercase;
        letter-spacing: 5px;
        font-weight: 700;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.85rem;
        margin-bottom: 0.6rem;
    }
    .page-eyebrow::before,
    .page-eyebrow::after {
        content: '';
        width: 50px; height: 3px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 3px;
    }

    .page-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(3.2rem, 6vw, 5.5rem);
        font-weight: 900;
        margin: 0 0 0.85rem;
        background: linear-gradient(135deg, #1E1B4B 0%, #3730A3 40%, #065F46 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        line-height: 1.05;
    }

    .page-title-line {
        display: block;
        width: 90px; height: 5px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 5px;
        margin: 0 auto 2.5rem;
    }

    /* ── Profile Image (left) ── */
    .profile-image-section {
        display: flex;
        justify-content: center;
        align-items: flex-start;
        padding: 1rem;
        animation: fadeInLeft 1s ease forwards;
    }
    @keyframes fadeInLeft {
        from { opacity: 0; transform: translateX(-50px); }
        to   { opacity: 1; transform: translateX(0); }
    }

    .profile-frame-outer {
        position: relative;
        width: 420px;
        height: 510px;
    }
    .profile-card-back-1 {
        position: absolute;
        top: -14px; left: -14px;
        width: 100%; height: 100%;
        background: linear-gradient(135deg, #7C6BC4 0%, #5B4FA0 100%);
        border-radius: 28px;
        z-index: 0;
        opacity: 0.6;
    }
    .profile-card-back-2 {
        position: absolute;
        top: 14px; left: 14px;
        width: 100%; height: 100%;
        background: linear-gradient(135deg, #34D399 0%, #059669 100%);
        border-radius: 28px;
        z-index: 0;
        opacity: 0.4;
    }
    .profile-image-box {
        position: relative;
        z-index: 2;
        width: 100%; height: 100%;
        border-radius: 24px;
        overflow: hidden;
        box-shadow: 0 30px 70px rgba(30, 27, 75, 0.3);
        transition: transform 0.4s ease, box-shadow 0.4s ease;
    }
    .profile-image-box:hover {
        transform: translateY(-10px) scale(1.01);
        box-shadow: 0 40px 90px rgba(30, 27, 75, 0.4);
    }
    .profile-image-box img {
        width: 100%; height: 100%;
        object-fit: cover;
        object-position: center top;
        display: block;
        border-radius: 24px;
    }
    .profile-image-box::after {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.12), transparent);
        transition: left 0.6s ease;
        border-radius: 24px;
    }
    .profile-image-box:hover::after { left: 100%; }

    .profile-badge {
        position: absolute;
        bottom: -15px; right: -15px;
        z-index: 10;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white;
        padding: 0.7rem 1.4rem;
        border-radius: 50px;
        font-size: 0.92rem;
        font-weight: 700;
        letter-spacing: 1.2px;
        box-shadow: 0 8px 30px rgba(91, 79, 160, 0.5);
        animation: badgePulse 3s ease-in-out infinite;
        white-space: nowrap;
    }
    @keyframes badgePulse {
        0%, 100% { box-shadow: 0 8px 25px rgba(91, 79, 160, 0.5); }
        50%       { box-shadow: 0 8px 40px rgba(91, 79, 160, 0.8); }
    }

    /* ── Right Content ── */
    .about-content {
        padding: 1.5rem 1rem 1rem 2.5rem;
        animation: fadeInRight 1s ease forwards;
    }
    @keyframes fadeInRight {
        from { opacity: 0; transform: translateX(50px); }
        to   { opacity: 1; transform: translateX(0); }
    }

    .intro-label {
        font-size: 1.15rem;
        color: #5B4FA0;
        text-transform: uppercase;
        letter-spacing: 5px;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 0.6rem;
        margin-bottom: 0.6rem;
    }
    .intro-label::before {
        content: '';
        display: inline-block;
        width: 40px; height: 3px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 3px;
    }

    .about-name {
        font-family: 'Playfair Display', serif;
        font-size: clamp(2.5rem, 4vw, 3.8rem);
        font-weight: 900;
        margin: 0.4rem 0 0.85rem;
        background: linear-gradient(135deg, #1E1B4B 0%, #3730A3 40%, #065F46 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        line-height: 1.1;
    }

    .role-tag {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.6rem 1.4rem;
        background: linear-gradient(135deg, rgba(91,79,160,0.12), rgba(5,150,105,0.12));
        color: #1E1B4B;
        border-radius: 50px;
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 1.75rem;
        border: 1.5px solid rgba(91,79,160,0.3);
    }

    .description {
        font-size: 1.15rem;
        color: #334155;
        line-height: 2;
        margin-bottom: 1.4rem;
        font-weight: 400;
    }

    .description strong {
        color: #5B4FA0;
        font-weight: 700;
    }

    .highlight-box {
        background: linear-gradient(135deg, rgba(91,79,160,0.08), rgba(5,150,105,0.08));
        border-left: 5px solid #5B4FA0;
        padding: 1.5rem 1.75rem;
        border-radius: 0 20px 20px 0;
        margin: 1.75rem 0;
        position: relative;
        overflow: hidden;
    }
    .highlight-box::before {
        content: '"';
        position: absolute;
        top: -10px; left: 10px;
        font-family: 'Playfair Display', serif;
        font-size: 6rem;
        color: rgba(91,79,160,0.12);
        line-height: 1;
    }
    .highlight-box p {
        margin: 0;
        color: #1E1B4B;
        font-style: italic;
        font-size: 1.15rem;
        line-height: 1.85;
        position: relative;
        z-index: 1;
        font-weight: 500;
    }

    /* ── Info Cards ── */
    .info-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1.25rem;
        margin-top: 3rem;
        animation: slideUp 1s ease forwards;
        animation-delay: 0.3s;
        opacity: 0;
        animation-fill-mode: forwards;
    }
    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .info-card {
        background: rgba(255, 255, 255, 0.88);
        padding: 1.6rem;
        border-radius: 22px;
        border: 1.5px solid rgba(91, 79, 160, 0.18);
        transition: all 0.3s ease;
        backdrop-filter: blur(15px);
        box-shadow: 0 4px 20px rgba(30, 27, 75, 0.07);
        position: relative;
        overflow: hidden;
    }
    .info-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 22px 22px 0 0;
    }
    .info-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 18px 45px rgba(30, 27, 75, 0.15);
        border-color: rgba(91, 79, 160, 0.4);
    }

    .info-icon {
        width: 50px; height: 50px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 1rem;
        color: white;
        box-shadow: 0 6px 18px rgba(91, 79, 160, 0.35);
    }
    .info-label {
        font-size: 0.82rem;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.4rem;
        font-weight: 600;
    }
    .info-value {
        font-size: 1.1rem;
        color: #1E1B4B;
        font-weight: 700;
    }

    /* ── Skills ── */
    .skills-wrapper {
        margin-top: 3rem;
        padding: 2.25rem;
        background: rgba(255, 255, 255, 0.75);
        border-radius: 26px;
        border: 1.5px solid rgba(91, 79, 160, 0.18);
        backdrop-filter: blur(15px);
        box-shadow: 0 6px 30px rgba(30, 27, 75, 0.08);
        animation: slideUp 1s ease forwards;
        animation-delay: 0.5s;
        opacity: 0;
        animation-fill-mode: forwards;
    }

    .skills-header {
        display: flex;
        align-items: center;
        gap: 0.85rem;
        margin-bottom: 1.75rem;
    }
    .skills-header-icon {
        width: 48px; height: 48px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        flex-shrink: 0;
        box-shadow: 0 6px 18px rgba(91, 79, 160, 0.35);
    }
    .skills-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.85rem;
        color: #1E1B4B;
        font-weight: 800;
        margin: 0;
    }

    .skills-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.9rem;
    }
    .skill-tag {
        padding: 0.65rem 1.4rem;
        background: white;
        color: #1E1B4B;
        border-radius: 50px;
        font-size: 0.98rem;
        font-weight: 600;
        border: 2px solid rgba(91, 79, 160, 0.25);
        transition: all 0.3s ease;
        cursor: default;
        box-shadow: 0 2px 10px rgba(30, 27, 75, 0.06);
    }
    .skill-tag:hover {
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white;
        border-color: transparent;
        transform: translateY(-4px);
        box-shadow: 0 8px 25px rgba(91, 79, 160, 0.4);
    }

    /* ── Marquee ── */
    .marquee-wrapper {
        overflow: hidden;
        margin-top: 3.5rem;
        padding: 1.25rem 0;
        border-top: 2px solid rgba(91, 79, 160, 0.12);
        border-bottom: 2px solid rgba(91, 79, 160, 0.12);
        background: rgba(255, 255, 255, 0.4);
        backdrop-filter: blur(10px);
    }
    .marquee-track {
        display: flex;
        gap: 3.5rem;
        animation: marquee 22s linear infinite;
        white-space: nowrap;
    }
    .marquee-item {
        font-size: 1rem;
        color: #1E1B4B;
        font-weight: 600;
        letter-spacing: 2.5px;
        text-transform: uppercase;
        display: flex;
        align-items: center;
        gap: 0.85rem;
        flex-shrink: 0;
    }
    .marquee-dot {
        width: 8px; height: 8px;
        border-radius: 50%;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        flex-shrink: 0;
    }
    @keyframes marquee {
        from { transform: translateX(0); }
        to   { transform: translateX(-50%); }
    }

    /* ── Mobile ── */
    @media (max-width: 768px) {
        .profile-frame-outer { width: 300px; height: 380px; }
        .about-content { padding: 1.5rem 0.5rem; }
        .info-grid { grid-template-columns: 1fr; }
        .about-name { font-size: clamp(2rem, 6vw, 2.8rem); }
        .description { font-size: 1.05rem; }
        .highlight-box p { font-size: 1.05rem; }
        .skill-tag { font-size: 0.9rem; padding: 0.55rem 1.2rem; }
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────────────────────────
st.sidebar.markdown("""
<div style="text-align: center; padding: 1.75rem 0; border-bottom: 2px solid rgba(91,79,160,0.15); margin-bottom: 1.25rem;">
    <div style="width: 65px; height: 65px; border-radius: 50%;
                background: linear-gradient(135deg, #5B4FA0, #059669);
                display: flex; align-items: center; justify-content: center;
                margin: 0 auto 0.85rem;
                box-shadow: 0 6px 20px rgba(91,79,160,0.4);">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="white" stroke="none">
            <path d="M12 2L13.5 9.5L21 12L13.5 14.5L12 22L10.5 14.5L3 12L10.5 9.5L12 2Z"/>
        </svg>
    </div>
    <h3 style="font-family: 'Playfair Display', serif; color: #1E1B4B;
               margin: 0 0 0.3rem; font-size: 1.35rem; font-weight: 700;">Ronnie Bartolay</h3>
    <p style="color: #5B4FA0; margin: 0; font-size: 0.9rem;
              letter-spacing: 1.5px; text-transform: uppercase; font-weight: 600;">CS Student</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="display: flex; justify-content: center; gap: 0.85rem; padding: 0.85rem 0;">
    <a href="#" style="width: 42px; height: 42px; background: linear-gradient(135deg, #5B4FA0, #3730A3);
                       border-radius: 14px; display: flex; align-items: center; justify-content: center;
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(91,79,160,0.4);
                       transition: transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54
                     6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16
                     2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5
                     4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22">
            </path>
        </svg>
    </a>
    <a href="#" style="width: 42px; height: 42px; background: linear-gradient(135deg, #0369A1, #0284C7);
                       border-radius: 14px; display: flex; align-items: center; justify-content: center;
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(3,105,161,0.4);
                       transition: transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
            <rect x="2" y="9" width="4" height="12"></rect>
            <circle cx="4" cy="4" r="2"></circle>
        </svg>
    </a>
    <a href="https://www.facebook.com/bar.bridge.461292" style="width: 42px; height: 42px; background: linear-gradient(135deg, #1877F2, #0D5CB6);
                       border-radius: 14px; display: flex; align-items: center; justify-content: center;
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(24,119,242,0.4);
                       transition: transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path>
        </svg>
    </a>
    <a href="#" style="width: 42px; height: 42px; background: linear-gradient(135deg, #059669, #047857);
                       border-radius: 14px; display: flex; align-items: center; justify-content: center;
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(5,150,105,0.4);
                       transition: transform 0.2s ease;"
       onmouseover="this.style.transform='translateY(-3px)'"
       onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
            <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
            <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
        </svg>
    </a>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="margin-top: 1.25rem; padding: 1.15rem;
            background: linear-gradient(135deg, rgba(91,79,160,0.08), rgba(5,150,105,0.08));
            border-radius: 16px; border: 1.5px solid rgba(91,79,160,0.2);">
    <p style="color: #1E1B4B; font-size: 0.9rem; margin: 0;
              text-align: center; font-weight: 600;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#5B4FA0" stroke-width="2.5"
             style="vertical-align: middle; margin-right: 8px;">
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
    <p class="page-eyebrow">My Story</p>
    <h1 class="page-title">About Me</h1>
    <span class="page-title-line"></span>
</div>
""", unsafe_allow_html=True)

# ── Two-column layout ──────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1.15], gap="large")

# ── Left: Image ────────────────────────────────────────────────────────────────
with col1:
    if img_base64:
        st.markdown(f"""
        <div class="profile-image-section">
            <div class="profile-frame-outer">
                <div class="profile-card-back-1"></div>
                <div class="profile-card-back-2"></div>
                <div class="profile-image-box">
                    <img src="data:image/png;base64,{img_base64}" alt="Ronnie Bartolay">
                </div>
                <div class="profile-badge">✦ &nbsp;3rd Year CS Student</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="profile-image-section">
            <div class="profile-frame-outer">
                <div class="profile-card-back-1"></div>
                <div class="profile-card-back-2"></div>
                <div class="profile-image-box"
                     style="background: linear-gradient(135deg, #5B4FA0, #059669);
                            display:flex; align-items:center;
                            justify-content:center; font-size:5rem;">
                    👩‍💻
                </div>
                <div class="profile-badge">✦ &nbsp;3rd Year CS Student</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── Right: Content ─────────────────────────────────────────────────────────────
with col2:
    st.markdown('<div class="about-content">', unsafe_allow_html=True)
    st.markdown('<p class="intro-label">Get To Know Me</p>', unsafe_allow_html=True)
    st.markdown('<h2 class="about-name">I am Ronnie Bartolay</h2>', unsafe_allow_html=True)
    st.markdown("""
        <span class="role-tag">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M22 10v6M2 10l10-5 10 5-10 5z"/>
                <path d="M6 12v5c3 3 9 3 12 0v-5"/>
            </svg>
            CS Student &nbsp;•&nbsp; 3rd Year
        </span>
    """, unsafe_allow_html=True)
    st.markdown("""
        <p class="description">
            I'm a passionate <strong>Computer Science student</strong> currently in my
            third year of studies. Technology has always fascinated me, and I find joy in
            turning complex problems into elegant, user-friendly solutions through code.
        </p>
    """, unsafe_allow_html=True)
    st.markdown("""
        <div class="highlight-box">
            <p>"I believe that every line of code I write is a step toward building something
            meaningful. My journey in tech is driven by <strong>curiosity, creativity,</strong>
            and the desire to make a positive impact on people's lives."</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("""
        <p class="description">
            When I'm not coding, you'll find me on the <strong>volleyball court</strong>,
            lost in a <strong>good book</strong>, or exploring new movies. These hobbies
            keep me balanced and fuel my creativity in unexpected ways. I believe that a
            well-rounded life makes for a better developer.
        </p>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Info Cards ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="info-grid">
    <div class="info-card">
        <div class="info-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
                <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
            </svg>
        </div>
        <p class="info-label">Education</p>
        <p class="info-value">Computer Science, 3rd Year</p>
    </div>
    <div class="info-card">
        <div class="info-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                <circle cx="12" cy="10" r="3"></circle>
            </svg>
        </div>
        <p class="info-label">Location</p>
        <p class="info-value">Burias, Masbate, Philippines</p>
    </div>
    <div class="info-card">
        <div class="info-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <circle cx="12" cy="12" r="10"></circle>
                <polyline points="12 6 12 12 16 14"></polyline>
            </svg>
        </div>
        <p class="info-label">Experience</p>
        <p class="info-value">3+ Years Coding</p>
    </div>
    <div class="info-card">
        <div class="info-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                <polyline points="14 2 14 8 20 8"></polyline>
                <line x1="16" y1="13" x2="8" y2="13"></line>
                <line x1="16" y1="17" x2="8" y2="17"></line>
                <polyline points="10 9 9 9 8 9"></polyline>
            </svg>
        </div>
        <p class="info-label">Projects</p>
        <p class="info-value">5+ Completed</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Skills Section ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="skills-wrapper">
    <div class="skills-header">
        <div class="skills-header-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <polygon points="12 2 2 7 12 12 22 7 12 2"></polygon>
                <polyline points="2 17 12 22 22 17"></polyline>
                <polyline points="2 12 12 17 22 12"></polyline>
            </svg>
        </div>
        <h3 class="skills-title">Skills &amp; Technologies</h3>
    </div>
    <div class="skills-container">
        <span class="skill-tag">🐍 Python</span>
        <span class="skill-tag">⚡ JavaScript</span>
        <span class="skill-tag">🌐 HTML / CSS</span>
        <span class="skill-tag">☕ Java</span>
        <span class="skill-tag">⚙️ C++</span>
        <span class="skill-tag">🗄️ SQL</span>
        <span class="skill-tag">🔧 Git</span>
        <span class="skill-tag">🧠 Problem Solving</span>
        <span class="skill-tag">🎨 UI / UX Design</span>
        <span class="skill-tag">📊 Data Structures</span>
        <span class="skill-tag">🔁 Algorithms</span>
        <span class="skill-tag">💾 Database Management</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Marquee Banner ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="marquee-wrapper">
    <div class="marquee-track">
        <span class="marquee-item"><span class="marquee-dot"></span>Volleyball</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Web Development</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Coding</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Music</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Reading Books</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Problem Solving</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Volleyball</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Web Development</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Coding</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Music</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Reading Books</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Problem Solving</span>
    </div>
</div>
""", unsafe_allow_html=True)