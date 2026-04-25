import streamlit as st
import base64

# Page configuration
st.set_page_config(
    page_title="Hobbies | Ronnie Bartolay",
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
        margin: 0 0 0.6rem;
        background: linear-gradient(135deg, #1E1B4B 0%, #3730A3 40%, #065F46 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        line-height: 1.05;
    }
    .page-subtitle {
        color: #334155;
        font-size: 1.2rem;
        font-weight: 500;
        margin: 0.25rem 0 0.85rem;
    }
    .page-title-line {
        display: block;
        width: 90px; height: 5px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 5px;
        margin: 0 auto 2.75rem;
    }

    /* ── Category Header ── */
    .category-section {
        margin-bottom: 1rem;
        animation: slideUp 0.9s ease forwards;
        opacity: 0;
        animation-fill-mode: forwards;
    }
    .category-section:nth-child(1) { animation-delay: 0.1s; }
    .category-section:nth-child(2) { animation-delay: 0.25s; }
    .category-section:nth-child(3) { animation-delay: 0.4s; }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .category-header {
        display: flex;
        align-items: center;
        gap: 1.1rem;
        margin-bottom: 1.75rem;
        padding: 1.25rem 1.75rem;
        background: rgba(255, 255, 255, 0.88);
        border-radius: 22px;
        border-left: 5px solid #5B4FA0;
        backdrop-filter: blur(15px);
        box-shadow: 0 6px 25px rgba(30, 27, 75, 0.09);
        border-top: 1px solid rgba(255, 255, 255, 0.95);
    }
    .category-icon {
        width: 58px; height: 58px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 18px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        flex-shrink: 0;
        box-shadow: 0 6px 18px rgba(91, 79, 160, 0.4);
    }
    .category-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.85rem;
        color: #1E1B4B;
        margin: 0;
        font-weight: 800;
    }
    .category-count {
        font-size: 0.9rem;
        color: #5B4FA0;
        background: rgba(91, 79, 160, 0.1);
        padding: 0.4rem 1.1rem;
        border-radius: 50px;
        margin-left: auto;
        font-weight: 700;
        border: 1.5px solid rgba(91, 79, 160, 0.25);
        white-space: nowrap;
    }

    /* ── Gallery Cards ── */
    .gallery-card {
        background: rgba(255, 255, 255, 0.92);
        border-radius: 22px;
        overflow: hidden;
        box-shadow: 0 8px 30px rgba(30, 27, 75, 0.1);
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        transition: all 0.4s ease;
        position: relative;
        height: 100%;
        display: flex;
        flex-direction: column;
    }
    .gallery-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 22px 22px 0 0;
        z-index: 2;
    }
    .gallery-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 24px 55px rgba(30, 27, 75, 0.18);
        border-color: rgba(91, 79, 160, 0.3);
    }

    .gallery-card-img-wrap {
        position: relative;
        overflow: hidden;
        width: 100%;
        padding-top: 66.67%;
        background: linear-gradient(135deg, #F0F4FF 0%, #E8FFF4 100%);
    }
    .gallery-card-img-wrap img {
        position: absolute;
        top: 0; left: 0;
        width: 100%; height: 100%;
        object-fit: cover;
        display: block;
        transition: transform 0.5s ease;
    }
    .gallery-card:hover .gallery-card-img-wrap img {
        transform: scale(1.05);
    }
    .gallery-card-img-wrap::after {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent,
                    rgba(255, 255, 255, 0.15), transparent);
        transition: left 0.6s ease;
        z-index: 1;
    }
    .gallery-card:hover .gallery-card-img-wrap::after { left: 100%; }

    .gallery-card-body {
        padding: 1.25rem 1.4rem 1.5rem;
        position: relative;
        z-index: 1;
        flex-grow: 1;
        display: flex;
        flex-direction: column;
    }
    .gallery-card-title {
        font-weight: 700;
        color: #1E1B4B;
        font-size: 1.1rem;
        margin: 0 0 0.4rem;
    }
    .gallery-card-desc {
        font-size: 0.95rem;
        color: #475569;
        margin: 0;
        line-height: 1.7;
        flex-grow: 1;
        font-weight: 400;
    }

    /* ── Design Cards (no image) ── */
    .design-card {
        background: rgba(255, 255, 255, 0.88);
        border-radius: 24px;
        padding: 2.5rem 2.25rem;
        box-shadow: 0 8px 30px rgba(30, 27, 75, 0.09);
        border: 1.5px solid rgba(91, 79, 160, 0.15);
        transition: all 0.4s ease;
        text-align: center;
        position: relative;
        overflow: hidden;
        backdrop-filter: blur(15px);
        height: 100%;
        display: flex;
        flex-direction: column;
    }
    .design-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 24px 24px 0 0;
    }
    .design-card:hover {
        transform: translateY(-9px);
        box-shadow: 0 22px 55px rgba(30, 27, 75, 0.17);
        border-color: rgba(91, 79, 160, 0.35);
    }
    .design-icon-large {
        width: 88px; height: 88px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 24px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 1.75rem;
        color: white;
        box-shadow: 0 8px 25px rgba(91, 79, 160, 0.4);
        transition: transform 0.3s ease;
        flex-shrink: 0;
    }
    .design-card:hover .design-icon-large {
        transform: scale(1.08) rotate(3deg);
    }
    .design-card-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.6rem;
        color: #1E1B4B;
        margin-bottom: 1rem;
        font-weight: 800;
    }
    .design-card-desc {
        color: #334155;
        font-size: 1.05rem;
        line-height: 1.9;
        flex-grow: 1;
        font-weight: 400;
    }
    .design-tags {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 0.65rem;
        margin-top: 1.5rem;
    }
    .design-tag {
        padding: 0.5rem 1.2rem;
        background: rgba(91, 79, 160, 0.08);
        color: #1E1B4B;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 600;
        border: 1.5px solid rgba(91, 79, 160, 0.2);
        transition: all 0.3s ease;
    }
    .design-tag:hover {
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white;
        border-color: transparent;
        transform: translateY(-2px);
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

    /* ── Responsive ── */
    @media (min-width: 1400px) {
        .gallery-card-img-wrap { padding-top: 60%; }
    }
    @media (max-width: 1023px) and (min-width: 768px) {
        .gallery-card-img-wrap { padding-top: 75%; }
        .category-title { font-size: 1.6rem; }
    }
    @media (max-width: 767px) and (min-width: 600px) {
        .gallery-card-img-wrap { padding-top: 75%; }
        .page-title { font-size: 2.8rem; }
        .category-title { font-size: 1.5rem; }
    }
    @media (max-width: 599px) and (min-width: 480px) {
        .gallery-card-img-wrap { padding-top: 66.67%; }
        .page-title { font-size: 2.4rem; }
        .page-eyebrow { font-size: 0.95rem; letter-spacing: 3.5px; }
        .category-title { font-size: 1.35rem; }
        .gallery-card-body { padding: 1.1rem; }
        .gallery-card-title { font-size: 1rem; }
        .gallery-card-desc { font-size: 0.9rem; }
    }
    @media (max-width: 479px) and (min-width: 320px) {
        .gallery-card-img-wrap { padding-top: 66.67%; }
        .page-title { font-size: 2rem; }
        .page-subtitle { font-size: 1.05rem; }
        .category-header {
            padding: 1rem 1.1rem;
            gap: 0.8rem;
        }
        .category-icon { width: 48px; height: 48px; }
        .category-title { font-size: 1.2rem; }
        .category-count { font-size: 0.82rem; padding: 0.3rem 0.8rem; }
        .gallery-card-title { font-size: 1rem; }
        .gallery-card-desc { font-size: 0.88rem; }
        .gallery-card-body { padding: 1rem; }
        .design-card { padding: 1.75rem 1.4rem; }
        .design-icon-large { width: 70px; height: 70px; margin-bottom: 1.25rem; }
        .design-card-title { font-size: 1.35rem; }
        .design-card-desc { font-size: 0.95rem; }
    }
    @media (max-width: 319px) {
        .page-title { font-size: 1.8rem; }
        .category-title { font-size: 1.1rem; }
    }
    @media (max-width: 640px) {
        .stColumns > div {
            flex: 0 0 100% !important;
            max-width: 100% !important;
        }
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
    <p class="page-eyebrow">Beyond the Code</p>
    <h1 class="page-title">My Hobbies</h1>
    <p class="page-subtitle">Things that bring joy and balance to my life</p>
    <span class="page-title-line"></span>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# CATEGORY 1 — VOLLEYBALL
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="category-section">
    <div class="category-header">
        <div class="category-icon">
            <svg width="30" height="30" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <circle cx="12" cy="12" r="10"></circle>
                <path d="M12 2a10 10 0 0 1 10 10"></path>
                <path d="M12 22a10 10 0 0 0 10-10"></path>
                <path d="M2 12h20"></path>
            </svg>
        </div>
        <h2 class="category-title">Volleyball</h2>
        <span class="category-count">4 Photos</span>
    </div>
</div>
""", unsafe_allow_html=True)

volleyball = [
    ("h1.png", "Team Spirit",   "The energy of working together towards a common goal"),
    ("h2.png", "In Action",     "Every serve, every spike, every moment counts"),
    ("h3.png", "Court Moments", "Where passion meets dedication"),
    ("h4.png", "Victory",       "Celebrating wins and learning from losses"),
]

vcol1, vcol2, vcol3, vcol4 = st.columns(4, gap="medium")

for col, (img, title, desc) in zip(
        [vcol1, vcol2, vcol3, vcol4], volleyball):
    img_b64 = get_base64_image(f"assets/hobbies/{img}")
    with col:
        if img_b64:
            st.markdown(f"""
            <div class="gallery-card">
                <div class="gallery-card-img-wrap">
                    <img src="data:image/png;base64,{img_b64}" alt="{title}">
                </div>
                <div class="gallery-card-body">
                    <p class="gallery-card-title">{title}</p>
                    <p class="gallery-card-desc">{desc}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="gallery-card">
                <div class="gallery-card-img-wrap"
                     style="position:absolute; top:0; left:0; width:100%; height:100%;
                            display:flex; align-items:center; justify-content:center;
                            background: linear-gradient(135deg,#F0F4FF,#E8FFF4);">
                    <div style="font-size:3.5rem;">🏐</div>
                </div>
                <div class="gallery-card-body" style="margin-top: 66.67%;">
                    <p class="gallery-card-title">{title}</p>
                    <p class="gallery-card-desc">{desc}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# CATEGORY 2 — WATCHING MOVIES
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="category-section">
    <div class="category-header">
        <div class="category-icon">
            <svg width="30" height="30" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"></rect>
                <line x1="7"  y1="2"  x2="7"  y2="22"></line>
                <line x1="17" y1="2"  x2="17" y2="22"></line>
                <line x1="2"  y1="12" x2="22" y2="12"></line>
                <line x1="2"  y1="7"  x2="7"  y2="7"></line>
                <line x1="2"  y1="17" x2="7"  y2="17"></line>
                <line x1="17" y1="17" x2="22" y2="17"></line>
                <line x1="17" y1="7"  x2="22" y2="7"></line>
            </svg>
        </div>
        <h2 class="category-title">Watching Movies</h2>
        <span class="category-count">Stories That Inspire</span>
    </div>
</div>
""", unsafe_allow_html=True)

mc1, mc2 = st.columns(2, gap="large")

with mc1:
    st.markdown("""
    <div class="design-card">
        <div class="design-icon-large">
            <svg width="44" height="44" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <polygon points="5 3 19 12 5 21 5 3"></polygon>
            </svg>
        </div>
        <h3 class="design-card-title">Cinematic Journey</h3>
        <p class="design-card-desc">
            Movies transport me to different worlds, perspectives, and emotions.
            From thought-provoking dramas to heartwarming stories, each film adds
            a new dimension to my understanding of life and human connections.
        </p>
        <div class="design-tags">
            <span class="design-tag">🎭 Drama</span>
            <span class="design-tag">🚀 Sci-Fi</span>
            <span class="design-tag">🎥 Documentary</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with mc2:
    st.markdown("""
    <div class="design-card">
        <div class="design-icon-large"
             style="background:linear-gradient(135deg,#0369A1,#059669);">
            <svg width="44" height="44" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                <circle cx="9" cy="7" r="4"></circle>
                <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
            </svg>
        </div>
        <h3 class="design-card-title">Shared Experiences</h3>
        <p class="design-card-desc">
            There's something magical about watching films with friends and family.
            The discussions, the shared laughter, the collective silence during
            intense moments — these create memories that last beyond the credits.
        </p>
        <div class="design-tags">
            <span class="design-tag">👨‍👩‍👦 Family Time</span>
            <span class="design-tag">💬 Discussions</span>
            <span class="design-tag">🤝 Bonding</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# CATEGORY 3 — READING BOOKS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="category-section">
    <div class="category-header">
        <div class="category-icon">
            <svg width="30" height="30" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path>
                <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z">
                </path>
            </svg>
        </div>
        <h2 class="category-title">Reading Books</h2>
        <span class="category-count">Knowledge &amp; Imagination</span>
    </div>
</div>
""", unsafe_allow_html=True)

bc1, bc2 = st.columns(2, gap="large")

with bc1:
    st.markdown("""
    <div class="design-card">
        <div class="design-icon-large"
             style="background:linear-gradient(135deg,#0369A1,#3730A3);">
            <svg width="44" height="44" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="2" y1="12" x2="22" y2="12"></line>
                <path d="M12 2a15.3 15.3 0 0 1 4 10
                         15.3 15.3 0 0 1-4 10
                         15.3 15.3 0 0 1-4-10
                         15.3 15.3 0 0 1 4-10z"></path>
            </svg>
        </div>
        <h3 class="design-card-title">Endless Learning</h3>
        <p class="design-card-desc">
            Books are my gateway to endless knowledge. From technical programming
            guides to philosophical musings, every page turn brings new insights
            that shape my thinking and approach to problem-solving.
        </p>
        <div class="design-tags">
            <span class="design-tag">💻 Tech Books</span>
            <span class="design-tag">🧠 Philosophy</span>
            <span class="design-tag">🌱 Self-Development</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with bc2:
    st.markdown("""
    <div class="design-card">
        <div class="design-icon-large"
             style="background:linear-gradient(135deg,#059669,#0369A1);">
            <svg width="44" height="44" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M12 2l3.09 6.26L22 9.27l-5 4.87
                         1.18 6.88L12 17.77l-6.18 3.25L7
                         14.14 2 9.27l6.91-1.01L12 2z"></path>
            </svg>
        </div>
        <h3 class="design-card-title">Imagination Unleashed</h3>
        <p class="design-card-desc">
            Fiction fuels my creativity. Getting lost in a well-crafted story
            enhances my ability to think creatively, empathize with others, and
            approach coding challenges with fresh perspectives and innovative ideas.
        </p>
        <div class="design-tags">
            <span class="design-tag">📖 Fiction</span>
            <span class="design-tag">🧙 Fantasy</span>
            <span class="design-tag">🔍 Mystery</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Marquee ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="marquee-wrapper">
    <div class="marquee-track">
        <span class="marquee-item"><span class="marquee-dot"></span>Volleyball</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Movie Nights</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Reading</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Team Sports</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Sci-Fi Films</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Tech Books</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Creativity</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Exploration</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Volleyball</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Movie Nights</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Reading</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Team Sports</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Sci-Fi Films</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Tech Books</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Creativity</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Exploration</span>
    </div>
</div>
""", unsafe_allow_html=True)