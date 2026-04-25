import streamlit as st

# Custom CSS for sidebar styling
st.markdown("""
<style>
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #F8F4FF 0%, #F0E6FF 100%);
        border-right: 2px solid #D4C4E0;
    }
    
    /* Navigation items */
    .nav-container {
        padding: 1rem 0;
    }
    
    .nav-item {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        margin: 0.25rem 0;
        border-radius: 12px;
        transition: all 0.3s ease;
        cursor: pointer;
        text-decoration: none;
        color: #5B4B6A;
    }
    
    .nav-item:hover {
        background-color: rgba(147, 112, 219, 0.15);
        transform: translateX(5px);
    }
    
    .nav-item.active {
        background: linear-gradient(135deg, #9B7ED4 0%, #B8A1D9 100%);
        color: white;
        box-shadow: 0 4px 15px rgba(155, 126, 212, 0.3);
    }
    
    .nav-icon {
        width: 24px;
        height: 24px;
        margin-right: 12px;
        stroke-width: 2;
    }
    
    .nav-text {
        font-size: 0.95rem;
        font-weight: 500;
    }
    
    /* Profile section in sidebar */
    .sidebar-profile {
        text-align: center;
        padding: 1.5rem 1rem;
        border-bottom: 1px solid #E0D4E8;
        margin-bottom: 1rem;
    }
    
    .sidebar-profile h3 {
        color: #5B4B6A;
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
    }
    
    .sidebar-profile p {
        color: #8B7A9A;
        margin: 0.25rem 0 0 0;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# SVG Icons
ICONS = {
    "home": """<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>""",
    "user": """<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>""",
    "heart": """<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>""",
    "award": """<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/></svg>""",
    "folder": """<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>""",
    "mail": """<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>""",
}

def sidebar_navigation():
    """Render sidebar navigation with icons"""
    with st.sidebar:
        # Profile section
        st.markdown("""
        <div class="sidebar-profile">
            <h3>Ronnie Bartolay</h3>
            <p>CS Student</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        st.markdown('<div class="nav-container">', unsafe_allow_html=True)
        
        nav_items = [
            ("Home", "home", "Home"),
            ("About", "user", "1_About"),
            ("Hobbies", "heart", "2_Hobbies"),
            ("Certificates", "award", "3_Certificate"),
            ("Projects", "folder", "4_Projects"),
            ("Contact", "mail", "5_Contact"),
        ]
        
        for label, icon_key, page in nav_items:
            icon = ICONS.get(icon_key, "")
            st.markdown(f"""
            <a href="/{page}" target="_self" class="nav-item">
                {icon}
                <span class="nav-text">{label}</span>
            </a>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Footer
        st.markdown("""
        <div style="position: fixed; bottom: 0; padding: 1rem; color: #9B8AA5; font-size: 0.75rem;">
            Made with Streamlit
        </div>
        """, unsafe_allow_html=True)
