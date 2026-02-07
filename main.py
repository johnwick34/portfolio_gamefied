import streamlit as st
import os
import base64
import streamlit.components.v1 as components

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="Ifty's Arcade", page_icon="🕹️", layout="wide")

# 2. LOAD CSS
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# 3. HELPER FUNCTION
def get_img_as_base64(file_path):
    if not os.path.exists(file_path): return ""
    with open(file_path, "rb") as f: data = f.read()
    return base64.b64encode(data).decode().replace("\n", "")

# 4. SESSION STATE
if 'char_index' not in st.session_state: st.session_state.char_index = 0

# 5. DATASETS (Restored Skills & Education)
characters = [
    {"name": "COMMANDER ERWIN", "role": "The Leader & Strategist", "image": "images/erwin.jpg", "slug": "The_Vanguard", "color": "#DAA520"},
    {"name": "SENSEI KAKASHI", "role": "The Mentor & Guide", "image": "images/kakashi.jpg", "slug": "The_Mentor", "color": "#4CAF50"},
    {"name": "TONY STARK", "role": "The Architect", "image": "images/tony.jpg", "slug": "The_Architect", "color": "#2196F3"},
    {"name": "AIDEN PEARCE", "role": "The Grey Hat", "image": "images/aiden.jpg", "slug": "The_Phantom", "color": "#FF5722"}
]

tech_stack = [
    "Python", "C++", "Streamlit", "Cyber Security", 
    "Network Security", "Cryptography", "Linux", 
    "Ethical Hacking", "SQL", "Git"
]

education = [
    {
        "title": "B.Sc. in Computer Science & Engineering",
        "org": "Bangladesh Army International University of Science & Technology, Syedpu,Cumilla",
        "date": "2022 - Present",
        "desc": "Specializing in Cyber Security, Network Protocols, and Software Development."
    },
    {
        "title": "Higher Secondary Certificate",
        "org": "Ispahani Public School & College, Cumilla",
        "date": "2019 - 2021",
        "desc": "Science Group."
    }
]

# 6. NAVIGATION LOGIC
def next_char(): st.session_state.char_index = (st.session_state.char_index + 1) % len(characters)
def prev_char(): st.session_state.char_index = (st.session_state.char_index - 1) % len(characters)

# --- SECTION 1: HEADER & TITLE ---
current_dir = os.path.dirname(os.path.abspath(__file__))
profile_path = os.path.join(current_dir, "images", "profile.jpg") 

if os.path.exists(profile_path):
    img_b64 = get_img_as_base64(profile_path)
    st.markdown(f'<div style="display: flex; justify-content: center;"><img src="data:image/jpeg;base64,{img_b64}" class="profile-pic"></div>', unsafe_allow_html=True)

st.markdown("""
    <h1 style='text-align: center; margin-top: 10px;'>RAZAUL IBNA BARI</h1>
    <p style='text-align: center; color: #00FF00; font-family: "Press Start 2P"; font-size: 0.8rem;'>WELCOME TO IFTY'S ARCADE</p>
""", unsafe_allow_html=True)

# Resume Download
resume_path = os.path.join(current_dir, "resume.pdf")
if os.path.exists(resume_path):
    with open(resume_path, "rb") as f:
        c1, c2, c3 = st.columns([1, 1, 1])
        with c2: st.download_button("📄 DOWNLOAD MISSION REPORT", f, "Razaul_Resume.pdf", "application/pdf", use_container_width=True)

st.write("---")

import streamlit.components.v1 as components

# --- SECTION 2: CAROUSEL ---
st.markdown("<h3 style='text-align: center; margin-bottom: 20px;'>⬇️ CHOOSE YOUR CHARACTER ⬇️</h3>", unsafe_allow_html=True)

# Data Logic
N = len(characters)
idx_c = st.session_state.char_index
idx_p = (idx_c - 1) % N
idx_n = (idx_c + 1) % N
char_c, char_p, char_n = characters[idx_c], characters[idx_p], characters[idx_n]

img_c = get_img_as_base64(os.path.join(current_dir, char_c['image']))
img_p = get_img_as_base64(os.path.join(current_dir, char_p['image']))
img_n = get_img_as_base64(os.path.join(current_dir, char_n['image']))

# LAYOUT: 3 Columns
# vertical_alignment="center" ensures buttons stay in the middle relative to the card
col_left, col_mid, col_right = st.columns([1, 8, 1], vertical_alignment="center")

with col_left:
    # JUST THE BUTTON. No extra sizing arguments.
    st.button("◀", on_click=prev_char, key="p_btn")

with col_mid:
    # HTML CODE - FLUSH LEFT (NO SPACES AT START)
    st.markdown(f"""
<div class="carousel-container">
<div class="card-3d card-left"><img src="data:image/jpeg;base64,{img_p}" class="card-img"></div>
<a href="{char_c['slug']}" target="_self" style="text-decoration:none;">
<div class="card-3d card-center" style="border-color:{char_c['color']}; box-shadow:0 0 40px {char_c['color']}40;">
<img src="data:image/jpeg;base64,{img_c}" class="card-img">
<div class="card-overlay">
<h2 style="color:{char_c['color']}; font-size:1.4rem; margin:0; text-shadow:2px 2px 4px black;">{char_c['name']}</h2>
<p style="color:white; font-size:0.8rem; margin:5px 0;">{char_c['role']}</p>
<span style="font-size:0.7rem; color:#fff; border:1px solid {char_c['color']}; padding:4px 8px; border-radius:4px; background:rgba(0,0,0,0.6);">TAP TO START</span>
</div>
</div>
</a>
<div class="card-3d card-right"><img src="data:image/jpeg;base64,{img_n}" class="card-img"></div>
</div>
""", unsafe_allow_html=True)

with col_right:
    # JUST THE BUTTON. No extra sizing arguments.
    st.button("▶", on_click=next_char, key="n_btn")

st.write("---")
# --- SECTION 4: CAREER OBJECTIVE ---
st.markdown("### 🎯 OBJECTIVE")
st.markdown("""
<div class="section-box">
   I am driven to develop secure, scalable applications through full-stack technologies. I aspire to combine strong technical foundations with security awareness while growing as a problem-solver, mentor, and future cybersecurity professional.
</div>
""", unsafe_allow_html=True)
st.write("")

st.markdown("### 🎯 ABOUT ME")
st.markdown("""
<div class="section-box">
  I am a Computer Science and Engineering student majoring in Cyber Security, focused on designing secure, scalable, and user-centric systems. With experience in full-stack development, I aim to bridge technical complexity and real-world usability while continuously growing as a security-focused engineer and collaborative team contributor.
</div>
""", unsafe_allow_html=True)
st.write("")

# --- SECTION 5: SKILL SET (ARSENAL) ---
st.markdown("### 🛠️ ARSENAL (SKILLS)")
tech_html = '<div class="tech-container">'
for tech in tech_stack:
    tech_html += f'<div class="tech-badge">{tech}</div>'
tech_html += '</div>'
st.markdown(tech_html, unsafe_allow_html=True)
st.write("")

# --- SECTION 6: EDUCATION (CAMPAIGN HISTORY) ---
st.markdown("### ⏳ CAMPAIGN HISTORY")
for item in education:
    st.markdown(f"""
    <div class="timeline-box">
        <div class="timeline-title">{item['title']}</div>
        <span class="timeline-date">{item['date']} | {item['org']}</span>
        <p style="margin:0; font-size: 0.95rem; opacity: 0.8;">{item['desc']}</p>
    </div>
    """, unsafe_allow_html=True)

st.write("---")

# --- SECTION 7: CONTACT ME ---
st.subheader("📬 ESTABLISH UPLINK")

col_s1, col_s2, col_s3, col_s4, col_s5 = st.columns(5)
with col_s1: st.link_button("GitHub", "https://github.com/johnwick34", icon="💻", use_container_width=True)
with col_s2: st.link_button("LinkedIn", "https://linkedin.com", icon="👔", use_container_width=True)
with col_s3: st.link_button("Facebook", "https://facebook.com", icon="📘", use_container_width=True)
with col_s4: st.link_button("YouTube", "https://youtube.com", icon="▶️", use_container_width=True)
with col_s5: st.link_button("Email", "mailto:razaulbari360@gmail.com", icon="📧", use_container_width=True)

# --- FOOTER ---
st.markdown("""
<br>
<div style="text-align: center; font-size: 0.8rem; opacity: 0.7;">
    <p>📍 Based in Bangladesh | © 2026 Razaul Ibna Bari "Ifty"</p>
</div>
""", unsafe_allow_html=True)

# --- SWIPE LOGIC ---
swipe_script = """
<script>
    document.addEventListener('touchstart', handleTouchStart, false);
    document.addEventListener('touchmove', handleTouchMove, false);
    var xDown = null; var yDown = null;
    function handleTouchStart(evt) { xDown = evt.touches[0].clientX; yDown = evt.touches[0].clientY; };
    function handleTouchMove(evt) {
        if ( ! xDown || ! yDown ) { return; }
        var xDiff = xDown - evt.touches[0].clientX;
        var yDiff = yDown - evt.touches[0].clientY;
        if ( Math.abs( xDiff ) > Math.abs( yDiff ) ) {
            const btns = window.parent.document.querySelectorAll('button');
            if ( xDiff > 0 ) { for (const b of btns) if(b.innerText.includes("▶")) b.click(); }
            else { for (const b of btns) if(b.innerText.includes("◀")) b.click(); }
        }
        xDown = null; yDown = null;
    };
</script>
"""
components.html(swipe_script, height=0, width=0)