import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Contact | Ronnie Bartolay",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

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

    /* ── Contact Layout ── */
    .contact-container {
        display: grid; grid-template-columns: 1fr 1fr; gap: 3rem;
        max-width: 1200px; margin: 0 auto; padding: 0 2rem;
    }

    /* ── Info Cards ── */
    .contact-info-section { display: flex; flex-direction: column; gap: 1.5rem; }

    .info-card {
        background: rgba(255, 255, 255, 0.92); border-radius: 22px;
        padding: 1.75rem; box-shadow: 0 8px 30px rgba(30, 27, 75, 0.09);
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        display: flex; align-items: flex-start; gap: 1.25rem;
        transition: all 0.4s ease; position: relative; overflow: hidden;
        backdrop-filter: blur(15px); animation: slideUp 0.9s ease forwards;
        opacity: 0; animation-fill-mode: forwards;
    }
    .info-card:nth-child(1) { animation-delay: 0.15s; }
    .info-card:nth-child(2) { animation-delay: 0.25s; }
    .info-card:nth-child(3) { animation-delay: 0.35s; }

    .info-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 22px 22px 0 0;
    }
    .info-card:hover {
        transform: translateX(5px) translateY(-6px);
        box-shadow: 0 22px 55px rgba(30, 27, 75, 0.15);
        border-color: rgba(91, 79, 160, 0.3);
    }

    .info-icon {
        width: 56px; height: 56px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 16px; display: flex; align-items: center;
        justify-content: center; color: white; flex-shrink: 0;
        box-shadow: 0 6px 18px rgba(91, 79, 160, 0.4);
        transition: transform 0.3s ease;
    }
    .info-card:hover .info-icon { transform: scale(1.08) rotate(3deg); }

    .info-content h4 {
        font-family: 'Playfair Display', serif; font-size: 1.25rem;
        color: #1E1B4B; margin: 0 0 0.5rem; font-weight: 800;
    }
    .info-content p {
        color: #334155; margin: 0; font-size: 1rem;
        line-height: 1.7; font-weight: 400;
    }
    .info-content a {
        color: #5B4FA0; text-decoration: none; font-weight: 600;
        transition: color 0.3s ease;
    }
    .info-content a:hover { color: #059669; }

    /* ── Location Card ── */
    .location-card {
        background: rgba(255, 255, 255, 0.92); border-radius: 22px;
        overflow: hidden; box-shadow: 0 8px 30px rgba(30, 27, 75, 0.09);
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        margin-top: 0.5rem; position: relative; backdrop-filter: blur(15px);
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-delay: 0.45s; animation-fill-mode: forwards;
        transition: all 0.4s ease;
    }
    .location-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 22px 22px 0 0;
    }
    .location-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 22px 55px rgba(30, 27, 75, 0.15);
        border-color: rgba(91, 79, 160, 0.3);
    }
    .location-header {
        padding: 1.4rem 1.75rem;
        border-bottom: 1.5px solid rgba(91, 79, 160, 0.1);
        display: flex; align-items: center; gap: 0.85rem;
    }
    .location-header svg { color: #5B4FA0; }
    .location-header h4 {
        font-family: 'Playfair Display', serif; color: #1E1B4B;
        margin: 0; font-size: 1.25rem; font-weight: 800;
    }
    .map-container {
        position: relative; width: 100%; height: 300px;
        background: linear-gradient(135deg, #F0F4FF 0%, #E8FFF4 100%);
        display: flex; align-items: center; justify-content: center;
    }
    .map-placeholder { text-align: center; padding: 2rem; }
    .map-icon {
        width: 88px; height: 88px;
        background: linear-gradient(135deg, #5B4FA0, #059669);
        border-radius: 50%; display: flex; align-items: center;
        justify-content: center; margin: 0 auto 1.25rem;
        color: white; box-shadow: 0 8px 25px rgba(91, 79, 160, 0.4);
        transition: transform 0.3s ease;
    }
    .location-card:hover .map-icon { transform: scale(1.1) rotate(5deg); }
    .map-placeholder-title {
        color: #1E1B4B; font-weight: 700; margin: 0;
        font-size: 1.1rem; font-family: 'Playfair Display', serif;
    }
    .map-placeholder-sub {
        color: #475569; font-size: 0.95rem;
        margin: 0.3rem 0 0; font-weight: 500;
    }
    .location-address {
        padding: 1.4rem 1.75rem;
        background: linear-gradient(135deg,
            rgba(91, 79, 160, 0.04) 0%,
            rgba(5, 150, 105, 0.04) 100%);
    }
    .location-address p {
        margin: 0; color: #334155;
        font-size: 1rem; font-weight: 500;
    }
    .location-address p + p {
        margin-top: 0.6rem; font-size: 0.92rem;
        color: #475569; font-weight: 400;
    }

    /* ── Social Links ── */
    .social-section {
        margin-top: 1.75rem; animation: slideUp 0.9s ease forwards;
        opacity: 0; animation-delay: 0.55s; animation-fill-mode: forwards;
    }
    .social-title {
        font-size: 1.2rem; color: #1E1B4B; margin-bottom: 1.1rem;
        font-weight: 800; font-family: 'Playfair Display', serif;
    }
    .social-links { display: flex; gap: 1rem; }
    .social-link {
        width: 54px; height: 54px;
        background: rgba(255, 255, 255, 0.92);
        border-radius: 16px; display: flex; align-items: center;
        justify-content: center; color: #1E1B4B; text-decoration: none;
        box-shadow: 0 4px 18px rgba(30, 27, 75, 0.09);
        border: 1.5px solid rgba(91, 79, 160, 0.18);
        transition: all 0.3s ease; backdrop-filter: blur(12px);
        position: relative; overflow: hidden;
    }
    .social-link:hover {
        transform: translateY(-4px);
        background: linear-gradient(135deg, #5B4FA0, #059669);
        color: white; border-color: transparent;
        box-shadow: 0 10px 30px rgba(91, 79, 160, 0.4);
    }

    /* ── Availability Badge ── */
    .availability-badge {
        display: inline-flex; align-items: center; gap: 0.6rem;
        padding: 0.65rem 1.25rem;
        background: rgba(255, 255, 255, 0.92);
        border-radius: 50px; font-size: 0.95rem; color: #1E1B4B;
        font-weight: 600; margin-top: 1.25rem;
        border: 1.5px solid rgba(91, 79, 160, 0.2);
        backdrop-filter: blur(12px); animation: slideUp 0.9s ease forwards;
        opacity: 0; animation-delay: 0.65s; animation-fill-mode: forwards;
        box-shadow: 0 4px 15px rgba(30, 27, 75, 0.07);
    }
    .availability-dot {
        width: 10px; height: 10px; background: #059669;
        border-radius: 50%; animation: pulse 2s infinite;
        box-shadow: 0 0 0 0 rgba(5, 150, 105, 0.4);
        flex-shrink: 0;
    }
    @keyframes pulse {
        0%   { box-shadow: 0 0 0 0 rgba(5, 150, 105, 0.5); }
        70%  { box-shadow: 0 0 0 8px rgba(5, 150, 105, 0); }
        100% { box-shadow: 0 0 0 0 rgba(5, 150, 105, 0); }
    }

    /* ── Contact Form Section ── */
    .contact-form-section {
        background: rgba(255, 255, 255, 0.92); padding: 2.5rem;
        border-radius: 24px; box-shadow: 0 8px 30px rgba(30, 27, 75, 0.09);
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        position: relative; backdrop-filter: blur(15px);
        animation: slideUp 0.9s ease forwards; opacity: 0;
        animation-delay: 0.2s; animation-fill-mode: forwards;
        transition: all 0.4s ease;
    }
    .contact-form-section::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 24px 24px 0 0;
    }
    .contact-form-section:hover {
        transform: translateY(-8px);
        box-shadow: 0 22px 55px rgba(30, 27, 75, 0.15);
        border-color: rgba(91, 79, 160, 0.3);
    }
    .form-title {
        font-family: 'Playfair Display', serif; font-size: 1.85rem;
        color: #1E1B4B; margin-bottom: 0.5rem; font-weight: 800;
    }
    .form-subtitle {
        color: #475569; font-size: 1.05rem;
        margin-bottom: 1.75rem; font-weight: 400;
    }

    /* Form input overrides */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > div {
        background: rgba(255, 255, 255, 0.9) !important;
        border: 1.5px solid rgba(91, 79, 160, 0.25) !important;
        border-radius: 14px !important;
        font-size: 1rem !important;
        color: #1E1B4B !important;
        transition: all 0.3s ease !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #5B4FA0 !important;
        box-shadow: 0 0 0 3px rgba(91, 79, 160, 0.15) !important;
    }
    .stTextInput label, .stTextArea label, .stSelectbox label {
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        color: #1E1B4B !important;
    }
    .stButton > button,
    .stFormSubmitButton > button,
    button[kind="primary"],
    button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #5B4FA0, #059669) !important;
        color: white !important; border: none !important;
        border-radius: 50px !important; font-weight: 700 !important;
        font-size: 1.05rem !important;
        padding: 0.85rem 1.75rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 6px 25px rgba(91, 79, 160, 0.45) !important;
        letter-spacing: 0.3px !important;
    }
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    button[kind="primary"]:hover,
    button[data-testid="stBaseButton-primary"]:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 35px rgba(91, 79, 160, 0.6) !important;
    }

    /* Success message */
    .success-message {
        background: rgba(255, 255, 255, 0.95);
        border: 1.5px solid #059669;
        border-radius: 16px; padding: 1.1rem 1.25rem;
        margin-bottom: 1.1rem; display: flex;
        align-items: center; gap: 0.85rem;
        color: #065F46; font-weight: 600; font-size: 1rem;
        backdrop-filter: blur(12px);
        animation: slideUp 0.5s ease forwards;
        box-shadow: 0 4px 20px rgba(5, 150, 105, 0.15);
    }

    /* ── FAQ Section ── */
    .faq-section {
        max-width: 860px; margin: 4.5rem auto 0;
        padding: 0 2rem; animation: slideUp 0.9s ease forwards;
        opacity: 0; animation-delay: 0.35s; animation-fill-mode: forwards;
    }
    .faq-title {
        font-family: 'Playfair Display', serif; color: #1E1B4B;
        text-align: center; margin-bottom: 2.25rem; font-weight: 800;
        font-size: 2rem; display: flex; align-items: center;
        justify-content: center; gap: 0.6rem;
    }
    .faq-card {
        background: rgba(255, 255, 255, 0.92); padding: 1.75rem;
        border-radius: 22px;
        border: 1.5px solid rgba(91, 79, 160, 0.12);
        margin-bottom: 1.1rem; transition: all 0.4s ease;
        position: relative; overflow: hidden; backdrop-filter: blur(15px);
        box-shadow: 0 4px 20px rgba(30, 27, 75, 0.07);
    }
    .faq-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #5B4FA0, #059669);
        border-radius: 22px 22px 0 0; opacity: 0; transition: opacity 0.3s ease;
    }
    .faq-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 18px 45px rgba(30, 27, 75, 0.14);
        border-color: rgba(91, 79, 160, 0.3);
    }
    .faq-card:hover::before { opacity: 1; }
    .faq-card h4 {
        color: #1E1B4B; margin: 0 0 0.6rem; font-size: 1.15rem;
        font-family: 'Playfair Display', serif; font-weight: 800;
    }
    .faq-card p {
        color: #334155; margin: 0; font-size: 1rem;
        line-height: 1.85; font-weight: 400;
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
        .contact-container { grid-template-columns: 1fr; gap: 2rem; }
        .map-container { height: 250px; }
        .contact-form-section { padding: 2rem; }
        .form-title { font-size: 1.6rem; }
    }
    @media (max-width: 640px) {
        .contact-container { padding: 0 1rem; }
        .info-card { flex-direction: column; text-align: center; }
        .info-icon { margin: 0 auto; }
        .social-links { justify-content: center; }
        .faq-section { padding: 0 1rem; }
        .faq-title { font-size: 1.6rem; }
        .contact-form-section { padding: 1.5rem; }
    }
    @media (max-width: 480px) {
        .category-header { padding: 1rem 1.1rem; gap: 0.8rem; }
        .category-icon { width: 48px; height: 48px; }
        .category-title { font-size: 1.4rem; }
        .info-card { padding: 1.4rem; }
        .info-content h4 { font-size: 1.1rem; }
        .info-content p { font-size: 0.95rem; }
        .faq-card { padding: 1.4rem; }
        .faq-card h4 { font-size: 1.05rem; }
        .faq-card p { font-size: 0.95rem; }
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
    <a href="#" style="width:42px; height:42px;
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
    <p class="page-eyebrow">Let's Connect</p>
    <h1 class="page-title">Get In Touch</h1>
    <p class="page-subtitle">Let's connect and create something amazing together</p>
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
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07
                         19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1
                         4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0
                         0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1
                         2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z">
                </path>
            </svg>
        </div>
        <h2 class="category-title">Contact Information</h2>
        <span class="category-count">3 Ways to Reach</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Two-Column Layout ──────────────────────────────────────────────────────────
col_left, col_right = st.columns([1, 1], gap="large")

# ── LEFT: Contact Info ─────────────────────────────────────────────────────────
with col_left:
    st.markdown('<div class="contact-info-section">', unsafe_allow_html=True)

    # Email Card
    st.markdown("""
    <div class="info-card">
        <div class="info-icon">
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4
                         c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
                <polyline points="22,6 12,13 2,6"></polyline>
            </svg>
        </div>
        <div class="info-content">
            <h4>Email Address</h4>
            <p><a href="mailto:ronnie.bartolay@email.com">
                ronnie.bartolay@email.com
            </a></p>
            <p style="font-size:0.88rem; margin-top:0.3rem; color:#475569;">
                I typically respond within 24 hours
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Phone Card
    st.markdown("""
    <div class="info-card">
        <div class="info-icon">
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none"
                 stroke="currentColor" stroke-width="2.5">
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07
                         19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0
                         1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81
                         2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27
                         a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7
                         A2 2 0 0 1 22 16.92z"></path>
            </svg>
        </div>
        <div class="info-content">
            <h4>Phone Number</h4>
            <p><a href="tel:+639XXXXXXXXX">+63 9XX XXX XXXX</a></p>
            <p style="font-size:0.88rem; margin-top:0.3rem; color:#475569;">
                Available Mon–Sat, 9AM–6PM PHT
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Location Card
    st.markdown("""
    <div class="location-card">
        <div class="location-header">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                 stroke="#5B4FA0" stroke-width="2.5">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                <circle cx="12" cy="10" r="3"></circle>
            </svg>
            <h4>Location</h4>
        </div>
        <div class="map-container">
            <div class="map-placeholder">
                <div class="map-icon">
                    <svg width="44" height="44" viewBox="0 0 24 24" fill="none"
                         stroke="currentColor" stroke-width="2.5">
                        <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z">
                        </path>
                        <circle cx="12" cy="10" r="3"></circle>
                    </svg>
                </div>
                <p class="map-placeholder-title">Burias, Masbate</p>
                <p class="map-placeholder-sub">Philippines</p>
            </div>
        </div>
        <div class="location-address">
            <p>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none"
                     stroke="#5B4FA0" stroke-width="2.5"
                     style="vertical-align:middle; margin-right:8px;">
                    <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                    <circle cx="12" cy="10" r="3"></circle>
                </svg>
                Burias Island, Masbate Province, Philippines
            </p>
            <p>
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="2.5"
                     style="vertical-align:middle; margin-right:6px;">
                    <circle cx="12" cy="12" r="10"></circle>
                    <polyline points="12 6 12 12 16 14"></polyline>
                </svg>
                Local Time: GMT+8 (Philippine Standard Time)
            </p>
        </div>
    </div>

    <div style="margin-top: 1.25rem;">
        <iframe
            src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d249000.123456789!2d123.123456789!3d12.345678901!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x33a1234567890abc%3A0xdef1234567890ab!2sBurias%2C%20Masbate!5e0!3m2!1sen!2sph!4v1234567890123"
            width="100%" height="200"
            style="border:0; border-radius:14px;
                   box-shadow: 0 6px 20px rgba(30,27,75,0.1);"
            allowfullscreen="" loading="lazy"
            referrerpolicy="no-referrer-when-downgrade">
        </iframe>
    </div>
    """, unsafe_allow_html=True)

    # Social Links
    st.markdown("""
    <div class="social-section">
        <h4 class="social-title">Connect With Me</h4>
        <div class="social-links">
            <a href="#" class="social-link" title="GitHub">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="2">
                    <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0
                             0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0
                             0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16
                             2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09
                             1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5
                             3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9
                             18.13V22"></path>
                </svg>
            </a>
            <a href="#" class="social-link" title="LinkedIn">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="2">
                    <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2
                             2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
                    <rect x="2" y="9" width="4" height="12"></rect>
                    <circle cx="4" cy="4" r="2"></circle>
                </svg>
            </a>
            <a href="https://www.facebook.com/bar.bridge.461292" class="social-link" title="Facebook">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="2">
                    <path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7
                             a1 1 0 0 1 1-1h3z"></path>
                </svg>
            </a>
            <a href="#" class="social-link" title="Instagram">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="2">
                    <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
                    <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z">
                    </path>
                    <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
                </svg>
            </a>
        </div>
    </div>

    <div class="availability-badge">
        <span class="availability-dot"></span>
        <span>Currently open for opportunities</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── RIGHT: Contact Form ────────────────────────────────────────────────────────
with col_right:
    st.markdown('<div class="contact-form-section">', unsafe_allow_html=True)
    st.markdown("""
    <h3 class="form-title">Send a Message</h3>
    <p class="form-subtitle">Have a project in mind? Let's talk about it.</p>
    """, unsafe_allow_html=True)

    with st.form("contact_form", clear_on_submit=True):
        name    = st.text_input("Your Name",  placeholder="Juan dela Cruz")
        email   = st.text_input("Your Email", placeholder="juan@example.com")
        subject = st.selectbox("Subject", [
            "Select a subject...",
            "Project Collaboration",
            "Job Opportunity",
            "Freelance Work",
            "General Inquiry",
            "Other"
        ])
        message = st.text_area(
            "Your Message",
            placeholder="Tell me about your project or inquiry...",
            height=165
        )
        submitted = st.form_submit_button(
            "Send Message",
            use_container_width=True,
            type="primary"
        )

        if submitted:
            if name and email and subject != "Select a subject..." and message:
                st.markdown("""
                <div class="success-message">
                    <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                         stroke="#059669" stroke-width="2.5">
                        <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                        <polyline points="22 4 12 14.01 9 11.01"></polyline>
                    </svg>
                    Message sent successfully! I will get back to you within 24 hours.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error("Please fill in all fields before sending.")

    st.markdown('</div>', unsafe_allow_html=True)

# ── FAQ Section ────────────────────────────────────────────────────────────────
st.markdown('<div class="faq-section">', unsafe_allow_html=True)
st.markdown("""
<h3 class="faq-title">
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none"
         stroke="#5B4FA0" stroke-width="2.5">
        <circle cx="12" cy="12" r="10"></circle>
        <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path>
        <line x1="12" y1="17" x2="12.01" y2="17"></line>
    </svg>
    Frequently Asked Questions
</h3>
""", unsafe_allow_html=True)

st.markdown("""
<div class="faq-card">
    <h4>What type of projects do you work on?</h4>
    <p>I work on web applications, desktop software, and data analysis projects.
       I am particularly interested in Python development, database management
       systems, and building clean, user-friendly interfaces.</p>
</div>

<div class="faq-card">
    <h4>Are you available for freelance work?</h4>
    <p>Yes! I am currently open to freelance opportunities. Feel free to reach
       out with your project requirements and timeline and we can discuss how
       I can best help you achieve your goals.</p>
</div>

<div class="faq-card">
    <h4>What is your preferred method of communication?</h4>
    <p>Email is my preferred method for initial contact. For ongoing projects,
       we can move to video calls or messaging apps as needed to ensure smooth
       and efficient collaboration throughout the project.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── Marquee ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="marquee-wrapper">
    <div class="marquee-track">
        <span class="marquee-item"><span class="marquee-dot"></span>Open to Work</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Freelance Available</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Project Collaboration</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Quick Response</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Remote Friendly</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Let's Connect</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Open to Work</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Freelance Available</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Project Collaboration</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Quick Response</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Remote Friendly</span>
        <span class="marquee-item"><span class="marquee-dot"></span>Let's Connect</span>
    </div>
</div>
""", unsafe_allow_html=True)