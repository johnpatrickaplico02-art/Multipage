import streamlit as st
import base64
from streamlit.components.v1 import html

# Page configuration
st.set_page_config(
    page_title="Ronnie Bartolay | Portfolio",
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

    /* Hide streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp header [data-testid="stDecoration"] {display: none;}
    .stApp header .ezrtsby0 {display: none;}
    
    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
    }
    
    .main .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }

    .main {
        background: linear-gradient(160deg, #F8FAFC 0%, #F0F4FF 30%, #E8FFF4 60%, #F8FAFC 100%);
        min-height: 100vh;
    }

    /* ========== FLOATING DECORATIONS ========== */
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
        width: 400px;
        height: 400px;
        top: 3%;
        right: 2%;
        animation-delay: 0s;
    }

    .decoration-2 {
        background: radial-gradient(circle, #34D399, #059669);
        width: 350px;
        height: 350px;
        bottom: 5%;
        left: 2%;
        animation-delay: -5s;
    }

    .decoration-3 {
        background: radial-gradient(circle, #60A5FA, #3B82F6);
        width: 250px;
        height: 250px;
        top: 45%;
        left: 25%;
        animation-delay: -2.5s;
        opacity: 0.15;
    }

    @keyframes floatDeco {
        0%, 100% { transform: translateY(0px) scale(1); }
        50% { transform: translateY(-25px) scale(1.04); }
    }

    /* ========== PROFILE IMAGE ========== */
    .profile-image-section {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem 1rem;
        position: relative;
    }

    .profile-frame-outer {
        position: relative;
        width: 420px;
        height: 510px;
        animation: fadeInLeft 1s ease forwards;
    }

    .profile-card-back-1 {
        position: absolute;
        top: -14px;
        left: -14px;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, #7C6BC4 0%, #5B4FA0 100%);
        border-radius: 28px;
        z-index: 0;
        opacity: 0.6;
    }

    .profile-card-back-2 {
        position: absolute;
        top: 14px;
        left: 14px;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, #34D399 0%, #059669 100%);
        border-radius: 28px;
        z-index: 0;
        opacity: 0.4;
    }

    .profile-image-box {
        position: relative;
        z-index: 2;
        width: 100%;
        height: 100%;
        border-radius: 24px;
        overflow: hidden;
        box-shadow: 0 30px 70px rgba(55, 48, 107, 0.3);
        transition: transform 0.4s ease, box-shadow 0.4s ease;
    }

    .profile-image-box:hover {
        transform: translateY(-10px) scale(1.01);
        box-shadow: 0 40px 90px rgba(55, 48, 107, 0.4);
    }

    .profile-image-box img {
        width: 100%;
        height: 100%;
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

    .profile-image-box:hover::after {
        left: 100%;
    }

    .profile-badge {
        position: absolute;
        bottom: -15px;
        right: -15px;
        z-index: 10;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white;
        padding: 0.7rem 1.4rem;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 1.2px;
        box-shadow: 0 8px 30px rgba(91, 79, 160, 0.5);
        animation: badgePulse 3s ease-in-out infinite;
        white-space: nowrap;
    }

    @keyframes badgePulse {
        0%, 100% { box-shadow: 0 8px 25px rgba(91, 79, 160, 0.5); }
        50% { box-shadow: 0 8px 40px rgba(91, 79, 160, 0.75); }
    }

    /* ========== TYPING ANIMATION ========== */
    .typing-container {
        display: inline-block;
        font-family: 'Inter', sans-serif;
        font-size: 1.6rem;
        color: #475569;
        font-weight: 600;
        margin-top: 0.75rem;
        min-height: 2.5rem;
    }

    .typed-text {
        color: #5B4FA0;
        font-weight: 700;
    }

    .cursor {
        display: inline-block;
        width: 3px;
        height: 1.6rem;
        background: #5B4FA0;
        margin-left: 3px;
        vertical-align: middle;
        animation: blink 0.7s infinite;
        border-radius: 2px;
    }

    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
    }

    /* ========== HERO CONTENT ========== */
    .hero-content {
        padding: 2.5rem 1rem 1rem 2.5rem;
        animation: fadeInRight 1s ease forwards;
    }

    @keyframes fadeInLeft {
        from { opacity: 0; transform: translateX(-50px); }
        to { opacity: 1; transform: translateX(0); }
    }

    @keyframes fadeInRight {
        from { opacity: 0; transform: translateX(50px); }
        to { opacity: 1; transform: translateX(0); }
    }

    .greeting {
        font-family: 'Inter', sans-serif;
        font-size: 1.25rem;
        color: #5B4FA0;
        text-transform: uppercase;
        letter-spacing: 5px;
        margin-bottom: 0.6rem;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 0.6rem;
        animation: slideDown 0.8s ease forwards;
    }

    .greeting::before {
        content: '';
        display: inline-block;
        width: 40px;
        height: 3px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 3px;
    }

    @keyframes slideDown {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .name {
        font-family: 'Playfair Display', serif;
        font-size: clamp(3.5rem, 6vw, 6rem);
        color: #1E1B4B;
        margin: 0.4rem 0;
        line-height: 1.05;
        font-weight: 900;
        background: linear-gradient(135deg, #1E1B4B 0%, #3730A3 40%, #065F46 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: slideDown 0.9s ease forwards;
        animation-delay: 0.1s;
        opacity: 0;
        animation-fill-mode: forwards;
    }

    .tagline {
        font-size: 1.3rem;
        color: #334155;
        margin-top: 1.75rem;
        line-height: 2;
        max-width: 560px;
        font-weight: 400;
        animation: slideDown 1s ease forwards;
        animation-delay: 0.3s;
        opacity: 0;
        animation-fill-mode: forwards;
    }

    .tagline strong {
        color: #5B4FA0;
        font-weight: 700;
    }

    /* ========== STATS ========== */
    .stats-container {
        display: flex;
        gap: 1.25rem;
        margin-top: 2.5rem;
        flex-wrap: wrap;
        animation: slideUp 1s ease forwards;
        animation-delay: 0.5s;
        opacity: 0;
        animation-fill-mode: forwards;
    }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .stat-item {
        text-align: center;
        padding: 1.4rem 2rem;
        background: rgba(255, 255, 255, 0.85);
        border-radius: 20px;
        backdrop-filter: blur(20px);
        border: 1px solid rgba(91, 79, 160, 0.2);
        min-width: 120px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(30, 27, 75, 0.08);
        position: relative;
        overflow: hidden;
    }

    .stat-item::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 20px 20px 0 0;
    }

    .stat-item:hover {
        transform: translateY(-8px);
        box-shadow: 0 16px 45px rgba(91, 79, 160, 0.2);
        border-color: rgba(91, 79, 160, 0.4);
    }

    .stat-number {
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .stat-label {
        font-size: 0.85rem;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 0.4rem;
        font-weight: 600;
    }

    /* ========== CTA BUTTONS ========== */
    .cta-container {
        display: flex;
        gap: 1.25rem;
        margin-top: 2.5rem;
        flex-wrap: wrap;
        animation: slideUp 1s ease forwards;
        animation-delay: 0.6s;
        opacity: 0;
        animation-fill-mode: forwards;
    }

    .cta-button {
        display: inline-flex;
        align-items: center;
        gap: 0.7rem;
        padding: 1.1rem 2.2rem;
        border-radius: 50px;
        text-decoration: none !important;
        font-weight: 700;
        transition: all 0.3s ease;
        border: none;
        cursor: pointer;
        font-size: 1.1rem;
        letter-spacing: 0.5px;
        position: relative;
        overflow: hidden;
    }

    .cta-button:hover,
    .cta-button:focus,
    .cta-button:active,
    .cta-button:link,
    .cta-button:visited {
        text-decoration: none !important;
    }

    .cta-primary,
    .cta-primary:link,
    .cta-primary:visited,
    .cta-primary:hover,
    .cta-primary:active {
        background: linear-gradient(135deg, #5B4FA0 0%, #059669 100%);
        color: white !important;
        box-shadow: 0 8px 30px rgba(91, 79, 160, 0.45);
    }

    .cta-primary::before {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        transition: left 0.5s ease;
    }

    .cta-primary:hover::before {
        left: 100%;
    }

    .cta-primary:hover {
        transform: translateY(-4px);
        box-shadow: 0 14px 40px rgba(91, 79, 160, 0.6);
    }

    .cta-secondary {
        background: rgba(255, 255, 255, 0.9);
        color: #1E1B4B;
        border: 2.5px solid rgba(91, 79, 160, 0.35);
        backdrop-filter: blur(10px);
    }

    .cta-secondary:hover {
        background: rgba(91, 79, 160, 0.1);
        border-color: #5B4FA0;
        transform: translateY(-4px);
        box-shadow: 0 10px 30px rgba(91, 79, 160, 0.2);
        color: #1E1B4B;
    }

    /* ========== SOCIAL LINKS ========== */
    .social-links {
        display: flex;
        gap: 1.1rem;
        margin-top: 2.25rem;
        animation: slideUp 1s ease forwards;
        animation-delay: 0.7s;
        opacity: 0;
        animation-fill-mode: forwards;
    }

    .social-link {
        width: 54px;
        height: 54px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(255, 255, 255, 0.9);
        box-shadow: 0 4px 18px rgba(30, 27, 75, 0.1);
        transition: all 0.3s ease;
        color: #1E1B4B;
        text-decoration: none;
        border: 2px solid rgba(91, 79, 160, 0.15);
        backdrop-filter: blur(10px);
    }

    .social-link:hover {
        transform: translateY(-6px) rotate(5deg);
        box-shadow: 0 12px 35px rgba(91, 79, 160, 0.3);
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white;
        border-color: transparent;
    }

    /* ========== SCROLLING MARQUEE ========== */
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
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        flex-shrink: 0;
    }

    @keyframes marquee {
        from { transform: translateX(0); }
        to { transform: translateX(-50%); }
    }

    /* ========== SIDEBAR STYLES ========== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #F8FAFC 0%, #F0F4FF 100%) !important;
    }

    /* ========== MOBILE RESPONSIVE ========== */
    @media (max-width: 768px) {
        .profile-frame-outer {
            width: 300px;
            height: 380px;
        }

        .hero-content {
            padding: 1.5rem 0.5rem;
            text-align: center;
        }

        .greeting {
            justify-content: center;
            font-size: 1.1rem;
        }

        .greeting::before {
            display: none;
        }

        .tagline {
            max-width: 100%;
            font-size: 1.1rem;
        }

        .typing-container {
            font-size: 1.3rem;
        }

        .cta-container, .stats-container, .social-links {
            justify-content: center;
        }

        .cta-button {
            font-size: 1rem;
            padding: 1rem 1.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ── Typing animation script ──────────────────────────────────────────────────
html("""
<script>
    (function() {
        const roles = [
            "Computer Science Student",
            "Volleyball Player",
            "Creative Problem Solver",
            "Book Enthusiast",
            "3rd Year CS Student"
        ];
        let roleIndex = 0;
        let charIndex = 0;
        let isDeleting = false;
        let typingSpeed = 100;
        let hasStarted = false;

        function typeEffect() {
            const el = parent.document.getElementById('typed-role');
            if (!el) { setTimeout(typeEffect, 500); return; }

            const current = roles[roleIndex];

            if (!isDeleting) {
                el.textContent = current.substring(0, charIndex + 1);
                charIndex++;
                if (charIndex === current.length) {
                    isDeleting = true;
                    typingSpeed = 2000;
                } else {
                    typingSpeed = 80;
                }
            } else {
                el.textContent = current.substring(0, charIndex - 1);
                charIndex--;
                if (charIndex === 0) {
                    isDeleting = false;
                    roleIndex = (roleIndex + 1) % roles.length;
                    typingSpeed = 300;
                } else {
                    typingSpeed = 50;
                }
            }
            setTimeout(typeEffect, typingSpeed);
        }

        function startTyping() {
            if (hasStarted) return;
            const el = parent.document.getElementById('typed-role');
            if (el) {
                hasStarted = true;
                setTimeout(typeEffect, 500);
            } else {
                setTimeout(startTyping, 300);
            }
        }

        startTyping();
    })();
</script>
""", height=0)

# ── Sidebar ───────────────────────────────────────────────────────────────────
st.sidebar.markdown("""
<div style="text-align: center; padding: 1.75rem 0; border-bottom: 2px solid rgba(91, 79, 160, 0.15); margin-bottom: 1.25rem;">
    <div style="width: 65px; height: 65px; border-radius: 50%; background: linear-gradient(135deg, #5B4FA0, #059669); 
                display: flex; align-items: center; justify-content: center; margin: 0 auto 0.85rem; 
                box-shadow: 0 6px 20px rgba(91, 79, 160, 0.4);">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="white" stroke="none">
            <path d="M12 2L13.5 9.5L21 12L13.5 14.5L12 22L10.5 14.5L3 12L10.5 9.5L12 2Z"/>
        </svg>
    </div>
    <h3 style="font-family: 'Playfair Display', serif; color: #1E1B4B; margin: 0 0 0.3rem 0; font-size: 1.35rem; font-weight: 700;">Ronnie Bartolay</h3>
    <p style="color: #5B4FA0; margin: 0; font-size: 0.9rem; letter-spacing: 1.5px; text-transform: uppercase; font-weight: 600;">CS Student</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="display: flex; justify-content: center; gap: 0.85rem; padding: 0.85rem 0;">
    <a href="#" style="width: 42px; height: 42px; background: linear-gradient(135deg, #5B4FA0 0%, #3730A3 100%); 
                       border-radius: 14px; display: flex; align-items: center; justify-content: center; 
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(91,79,160,0.4);
                       transition: transform 0.2s ease;" onmouseover="this.style.transform='translateY(-3px)'" onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path>
        </svg>
    </a>
    <a href="#" style="width: 42px; height: 42px; background: linear-gradient(135deg, #0369A1 0%, #0284C7 100%); 
                       border-radius: 14px; display: flex; align-items: center; justify-content: center; 
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(3,105,161,0.4);
                       transition: transform 0.2s ease;" onmouseover="this.style.transform='translateY(-3px)'" onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
            <rect x="2" y="9" width="4" height="12"></rect>
            <circle cx="4" cy="4" r="2"></circle>
        </svg>
    </a>
    <a href="https://www.facebook.com/bar.bridge.461292" style="width: 42px; height: 42px; background: linear-gradient(135deg, #1877F2 0%, #0D5CB6 100%); 
                       border-radius: 14px; display: flex; align-items: center; justify-content: center; 
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(24,119,242,0.4);
                       transition: transform 0.2s ease;" onmouseover="this.style.transform='translateY(-3px)'" onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path>
        </svg>
    </a>
    <a href="#" style="width: 42px; height: 42px; background: linear-gradient(135deg, #059669 0%, #047857 100%); 
                       border-radius: 14px; display: flex; align-items: center; justify-content: center; 
                       color: white; text-decoration: none; box-shadow: 0 4px 15px rgba(5,150,105,0.4);
                       transition: transform 0.2s ease;" onmouseover="this.style.transform='translateY(-3px)'" onmouseout="this.style.transform='translateY(0)'">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
            <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
            <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
        </svg>
    </a>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="margin-top: 1.25rem; padding: 1.15rem; background: linear-gradient(135deg, rgba(91,79,160,0.08) 0%, rgba(5,150,105,0.08) 100%); 
            border-radius: 16px; border: 1.5px solid rgba(91,79,160,0.2);">
    <p style="color: #1E1B4B; font-size: 0.9rem; margin: 0; text-align: center; font-weight: 600;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#5B4FA0" stroke-width="2.5" 
             style="vertical-align: middle; margin-right: 8px;">
            <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
            <circle cx="12" cy="10" r="3"></circle>
        </svg>
        Burias, Masbate, Philippines
    </p>
</div>
""", unsafe_allow_html=True)

# ── Decorations ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="decoration decoration-1"></div>
<div class="decoration decoration-2"></div>
<div class="decoration decoration-3"></div>
""", unsafe_allow_html=True)

# ── Hero Layout ───────────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1.15], gap="large")

# ── Left: Profile Image ───────────────────────────────────────────────────────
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
                <div class="profile-badge">✦ &nbsp;Open to Opportunities</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="profile-image-section">
            <div class="profile-frame-outer">
                <div class="profile-card-back-1"></div>
                <div class="profile-card-back-2"></div>
                <div class="profile-image-box" style="background: linear-gradient(135deg, #5B4FA0, #059669);
                     display:flex; align-items:center; justify-content:center; font-size:5rem;">
                    👩‍💻
                </div>
                <div class="profile-badge">✦ &nbsp;Open to Opportunities</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── Right: Content ────────────────────────────────────────────────────────────
with col2:
    st.markdown('<div class="hero-content">', unsafe_allow_html=True)
    st.markdown('<p class="greeting">Hello, I\'m</p>', unsafe_allow_html=True)
    st.markdown('<h1 class="name">Ronnie<br>Bartolay</h1>', unsafe_allow_html=True)
    st.markdown('<div class="typing-container"><span id="typed-role" class="typed-text">Computer Science Student</span><span class="cursor"></span></div>', unsafe_allow_html=True)
    st.markdown('<p class="tagline">Passionate about <strong>technology</strong> and <strong>innovation</strong>. I love exploring new ideas, creating meaningful projects, and continuously learning to grow both personally and professionally.</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # CTA Buttons
    st.markdown("""
    <div class="cta-container">
        <a href="/1_About" target="_self" class="cta-button cta-primary">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                <circle cx="12" cy="7" r="4"></circle>
            </svg>
            About Me
        </a>
        <a href="/5_Contact" target="_self" class="cta-button cta-secondary">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
                <polyline points="22,6 12,13 2,6"></polyline>
            </svg>
            Get in Touch
        </a>
    </div>
    """, unsafe_allow_html=True)

    # Social Links
    st.markdown("""
    <div class="social-links">
        <a href="#" class="social-link" title="GitHub">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path>
            </svg>
        </a>
        <a href="#" class="social-link" title="LinkedIn">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
                <rect x="2" y="9" width="4" height="12"></rect>
                <circle cx="4" cy="4" r="2"></circle>
            </svg>
        </a>
        <a href="#" class="social-link" title="Email">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
                <polyline points="22,6 12,13 2,6"></polyline>
            </svg>
        </a>
        <a href="https://www.facebook.com/bar.bridge.461292" class="social-link" title="Facebook">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path>
            </svg>
        </a>
        <a href="#" class="social-link" title="Instagram">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
                <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
                <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
            </svg>
        </a>
    </div>
    """, unsafe_allow_html=True)

# ── Marquee Skills Banner ─────────────────────────────────────────────────────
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