# ✦ Ronnie Bartolay | Portfolio

A modern, responsive personal portfolio website built with **Streamlit** and **Python**, featuring a beautiful purple-green gradient design with glassmorphism effects.

---

## 🎨 Design Features

- **Modern Glassmorphism UI** — Frosted glass cards with subtle shadows and borders
- **Purple-Green Gradient Theme** — Consistent color scheme (#5B4FA0 to #059669)
- **Animated Floating Decorations** — Blurred gradient orbs that float in the background
- **Responsive Layout** — Adapts to desktop, tablet, and mobile screens
- **Smooth Animations** — Hover effects, transitions, and slide-up animations
- **Custom Sidebar** — Profile card with social media icons
- **Premium Typography** — Playfair Display + Inter font combination

---

## 🏗️ Project Structure

```
acct2/
│
├── Home.py                          # Main entry point / Landing page
├── sidebar.py                       # Sidebar navigation component (backup)
├── README.md                        # This file
│
├── pages/                           # Streamlit multipage navigation
│   ├── 1_About.py                   # About Me page
│   ├── 2_Hobbies.py                 # Hobbies & Interests (Volleyball, Movies, etc.)
│   ├── 3_Certificate.py             # Certificates & Achievements
│   ├── 4_Projects.py                # Projects Showcase
│   └── 5_Contact.py                 # Contact Form & Info
│
├── assets/                          # Static assets
│   ├── certificte/                  # Certificate images
│   │   ├── cert1.png               # Certificate 1
│   │   └── cert2.png               # Certificate 2
│   ├── hobbies/                     # Hobby gallery images
│   │   ├── h1.png                  # Volleyball photo 1
│   │   ├── h2.png                  # Volleyball photo 2
│   │   ├── h3.png                  # Volleyball photo 3
│   │   └── h4.png                  # Volleyball photo 4
│   └── profile/                     # Profile images
│       └── profile.png             # Main profile picture
│
└── __pycache__/                     # Python cache files
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the repository**

```bash
git clone <repository-url>
cd acct2
```

2. **Install dependencies**

```bash
pip install streamlit
```

3. **Run the application**

```bash
streamlit run Home.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📱 Pages Overview

| Page | Description | Features |
|------|-------------|----------|
| **Home** | Landing page with hero section | Profile image, bio, skills showcase, decorative animations |
| **About** | Personal introduction | Detailed bio, info cards, skills grid |
| **Hobbies** | Interests gallery | Volleyball photos, movie interests, design cards |
| **Certificate** | Achievements | Certificate cards with badges, verification, stats |
| **Projects** | Work showcase | Project cards, tech stack tags, filtering |
| **Contact** | Get in touch | Contact form, location map, social links, FAQ |

---

## 🎨 Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Primary Purple | `#5B4FA0` | Headings, gradients, icons |
| Deep Purple | `#1E1B4B` | Dark text, titles |
| Accent Green | `#059669` | Secondary gradients, hover states |
| Light Blue | `#F0F4FF` | Background accents |
| Mint | `#E8FFF4` | Background accents |
| Dark Slate | `#334155`, `#475569` | Body text |

---

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)** — Python web application framework
- **[Google Fonts](https://fonts.google.com/)** — Playfair Display & Inter typography
- **[SVG Icons](https://feathericons.com/)** — Custom inline SVG icons
- **CSS3** — Custom styling with animations and glassmorphism
- **Base64 Encoding** — Inline image embedding

---

## 📸 Screenshots

> *Screenshots to be added here*

---

## 🔄 Future Enhancements

- [ ] Dark mode toggle
- [ ] Blog section integration
- [ ] Project filtering by category
- [ ] Certificate verification links
- [ ] Testimonials section
- [ ] Resume/CV download

---

## 👨‍💻 Author

**Ronnie Bartolay**
- 🎓 3rd Year Computer Science Student
- 📍 Burias, Masbate, Philippines
- 💻 Passionate about coding and technology

---

## 📝 License

This project is for personal use and portfolio demonstration.

---

## 🙏 Acknowledgments

- Design inspired by modern glassmorphism trends
- Icons from Feather Icons (via SVG)
- Fonts from Google Fonts

---

<p align="center">
  Made with ❤️ using Streamlit
</p>
