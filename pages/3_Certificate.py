import streamlit as st
import base64

# Page configuration
st.set_page_config(
    page_title="Certificates | Ronnie Bartolay",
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

    /* ── Achievement Banner ── */
    .achievement-banner {
        background: rgba(255, 255, 255, 0.88); border-radius: 24px;
        padding: 2.5rem 2.25rem;
        box-shadow: 0 8px 30px rgba(30, 27, 75, 0.09);
        border: 1.5px solid rgba(91, 79, 160, 0.15);
        transition: all 0.4s ease; display: flex;
        align-items: center; gap: 1.75rem; flex-wrap: wrap;
        position: relative; overflow: hidden; backdrop-filter: blur(15px);
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-delay: 0.15s; animation-fill-mode: forwards;
    }
    .achievement-banner::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 24px 24px 0 0;
    }
    .achievement-banner:hover {
        transform: translateY(-8px);
        box-shadow: 0 22px 55px rgba(30, 27, 75, 0.17);
        border-color: rgba(91, 79, 160, 0.35);
    }
    .achievement-icon {
        width: 88px; height: 88px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 24px; display: flex; align-items: center;
        justify-content: center; color: white; flex-shrink: 0;
        box-shadow: 0 8px 25px rgba(91, 79, 160, 0.4);
        transition: transform 0.3s ease;
    }
    .achievement-banner:hover .achievement-icon {
        transform: scale(1.08) rotate(3deg);
    }
    .achievement-content h3 {
        font-family: 'Playfair Display', serif; font-size: 1.75rem;
        color: #1E1B4B; margin: 0 0 0.85rem; font-weight: 800;
    }
    .achievement-content p {
        color: #334155; font-size: 1.1rem; line-height: 1.9; margin: 0;
        font-weight: 400;
    }

    /* ── Stats Row ── */
    .stats-row {
        display: grid; grid-template-columns: repeat(4, 1fr);
        gap: 1.25rem; margin: 2.75rem 0 3.25rem;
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
        font-weight: 600; text-transform: uppercase;
        letter-spacing: 1.5px;
    }

    /* ── Certificate Cards ── */
    .certificate-card {
        background: rgba(255, 255, 255, 0.92); border-radius: 24px;
        overflow: hidden; box-shadow: 0 8px 30px rgba(30, 27, 75, 0.1);
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        transition: all 0.4s ease; position: relative;
        backdrop-filter: blur(15px);
    }
    .certificate-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 24px 24px 0 0; z-index: 2;
    }
    .certificate-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 26px 60px rgba(30, 27, 75, 0.18);
        border-color: rgba(91, 79, 160, 0.3);
    }
    .certificate-image-container {
        position: relative; overflow: hidden; padding: 1.75rem;
        background: linear-gradient(135deg, #F0F4FF 0%, #E8FFF4 100%);
    }
    .certificate-image {
        width: 100%; height: auto; border-radius: 14px;
        box-shadow: 0 6px 25px rgba(30, 27, 75, 0.12);
        transition: transform 0.5s ease; display: block;
    }
    .certificate-card:hover .certificate-image { transform: scale(1.04); }

    .certificate-image-container::after {
        content: ''; position: absolute; top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent,
                    rgba(255, 255, 255, 0.15), transparent);
        transition: left 0.6s ease; z-index: 1; pointer-events: none;
    }
    .certificate-card:hover .certificate-image-container::after { left: 100%; }

    .certificate-badge {
        position: absolute; top: 2rem; right: 2rem;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white; padding: 0.45rem 1.1rem; border-radius: 50px;
        font-size: 0.88rem; font-weight: 700; letter-spacing: 0.5px;
        box-shadow: 0 4px 18px rgba(91, 79, 160, 0.45); z-index: 3;
    }
    .certificate-content {
        padding: 1.5rem 1.75rem 1.75rem; position: relative; z-index: 1;
    }
    .certificate-title {
        font-family: 'Playfair Display', serif;
        font-weight: 800; color: #1E1B4B;
        font-size: 1.4rem; margin: 0 0 0.5rem; line-height: 1.2;
    }
    .certificate-issuer {
        display: flex; align-items: center; gap: 0.55rem;
        color: #5B4FA0; font-size: 1rem;
        font-weight: 600; margin-bottom: 1rem;
    }
    .certificate-desc {
        color: #334155; font-size: 1.05rem;
        line-height: 1.85; margin: 0 0 1.25rem;
        font-weight: 400;
    }
    .certificate-meta { display: flex; gap: 0.65rem; flex-wrap: wrap; }
    .meta-tag {
        display: flex; align-items: center; gap: 0.45rem;
        padding: 0.5rem 1.1rem;
        background: rgba(91, 79, 160, 0.08); border-radius: 50px;
        font-size: 0.9rem; color: #1E1B4B; font-weight: 600;
        border: 1.5px solid rgba(91, 79, 160, 0.2);
        transition: all 0.3s ease;
    }
    .meta-tag:hover {
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white; border-color: transparent;
        transform: translateY(-2px);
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
        background: linear-gradient(135deg, #5B4FA0 0%, #059669 100%);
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
    @media (max-width: 968px) {
        .stats-row { grid-template-columns: repeat(2, 1fr); }
        .achievement-banner { text-align: center; justify-content: center; }
        .achievement-content h3 { font-size: 1.5rem; }
    }
    @media (max-width: 640px) {
        .stats-row { grid-template-columns: repeat(2, 1fr); }
        .certificate-content { padding: 1.25rem; }
        .certificate-title { font-size: 1.2rem; }
        .certificate-desc { font-size: 0.95rem; }
    }
    @media (max-width: 480px) {
        .stats-row { grid-template-columns: 1fr; }
        .achievement-icon { width: 70px; height: 70px; }
        .cta-section { padding: 1.75rem 1.25rem; }
        .cta-section h3 { font-size: 1.5rem; }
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
    <p class="page-eyebrow">Achievements</p>
    <h1 class="page-title">My Certificates</h1>
    <p class="page-subtitle">Recognitions and achievements along my learning journey</p>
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
                <circle cx="12" cy="8" r="7"></circle>
                <polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"></polyline>
            </svg>
        </div>
        <h2 class="category-title">Professional Certifications</h2>
        <span class="category-count">2 Verified</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Achievement Banner ─────────────────────────────────────────────────────────
st.markdown("""
<div class="achievement-banner">
    <div class="achievement-icon">
        <svg width="44" height="44" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" stroke-width="2.5">
            <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
            <polyline points="22 4 12 14.01 9 11.01"></polyline>
        </svg>
    </div>
    <div class="achievement-content">
        <h3>Continuous Learning</h3>
        <p>Every certificate represents hours of dedication, learning, and growth.
           These achievements fuel my passion for technology and drive me to keep
           pushing forward on my journey in Computer Science.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Stats Row ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stats-row">
    <div class="stat-box">
        <div class="stat-box-number">2</div>
        <div class="stat-box-label">Certificates</div>
    </div>
    <div class="stat-box">
        <div class="stat-box-number">3+</div>
        <div class="stat-box-label">Years Learning</div>
    </div>
    <div class="stat-box">
        <div class="stat-box-number">10+</div>
        <div class="stat-box-label">Skills Gained</div>
    </div>
    <div class="stat-box">
        <div class="stat-box-number">100%</div>
        <div class="stat-box-label">Commitment</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Certificate Gallery ────────────────────────────────────────────────────────
certificates = [
    {
        "image": "assets/certificte/cert1.png",
        "title": "Certificate of Completion",
        "issuer": "ChatGpt For Python",
        "desc": "Recognized for outstanding dedication and commitment to continuous learning and professional growth in the field of technology.",
        "year": "2026",
        "badge": "Verified",
        "tag": "Completed"
    },
    {
        "image": "assets/certificte/cert2.png",
        "title": "Certificate of Completion",
        "issuer": "Introduction to JIRA",
        "desc": "Demonstrated proficiency in technical skills and practical application of programming concepts through rigorous assessment.",
        "year": "2026",
        "badge": "Verified",
        "tag": "Completed"
    },
]

col1, col2 = st.columns(2, gap="large")

for col, cert in zip([col1, col2], certificates):
    img_b64 = get_base64_image(cert["image"])
    with col:
        st.markdown('<div class="certificate-card">', unsafe_allow_html=True)
        st.markdown('<div class="certificate-image-container">', unsafe_allow_html=True)
        st.markdown(f'<span class="certificate-badge">{cert["badge"]}</span>', unsafe_allow_html=True)
        
        if img_b64:
            st.markdown(f'<img src="data:image/png;base64,{img_b64}" class="certificate-image" alt="{cert["title"]}">', unsafe_allow_html=True)
        else:
            st.markdown('''
            <div style="height:220px;background:linear-gradient(135deg,#F0F4FF,#E8FFF4);border-radius:14px;display:flex;align-items:center;justify-content:center;">
                <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#5B4FA0" stroke-width="1.5">
                    <circle cx="12" cy="8" r="7"></circle>
                    <polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"></polyline>
                </svg>
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<div class="certificate-content">', unsafe_allow_html=True)
        st.markdown(f'<p class="certificate-title">{cert["title"]}</p>', unsafe_allow_html=True)
        st.markdown(f'''
        <p class="certificate-issuer">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                <circle cx="12" cy="7" r="4"></circle>
            </svg>
            {cert["issuer"]}
        </p>
        ''', unsafe_allow_html=True)
        st.markdown(f'<p class="certificate-desc">{cert["desc"]}</p>', unsafe_allow_html=True)
        st.markdown(f'''
        <div class="certificate-meta">
            <span class="meta-tag">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                    <line x1="16" y1="2" x2="16" y2="6"></line>
                    <line x1="8"  y1="2" x2="8"  y2="6"></line>
                    <line x1="3"  y1="10" x2="21" y2="10"></line>
                </svg>
                {cert["year"]}
            </span>
            <span class="meta-tag">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon>
                </svg>
                {cert["tag"]}
            </span>
        </div>
        ''', unsafe_allow_html=True)
        st.markdown('</div></div>', unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ── CTA Section ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="cta-section">
    <h3>Always Growing, Always Learning</h3>
    <p>My journey doesn't stop here. I am continuously pursuing new certifications,
       expanding my skill set, and embracing every opportunity to grow as a
       Computer Science professional.</p>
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
        <span class="marquee-item"><span class="marquee-dot"></span>Certifications</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Professional Dev</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Technical Skills</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Continuous Learning</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Achievements</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Growth Mindset</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Certifications</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Professional Dev</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Technical Skills</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Continuous Learning</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Achievements</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Growth Mindset</span>
    </div>
</div>
""", unsafe_allow_html=True)