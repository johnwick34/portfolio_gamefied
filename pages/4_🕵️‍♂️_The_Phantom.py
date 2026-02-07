import streamlit as st

# 1. PAGE CONFIG
st.set_page_config(page_title="The Phantom | Cyber Security", page_icon="🕵️‍♂️", layout="wide")

# 2. LOAD CSS
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Custom CSS for this page specifically (Orange/Hacker Theme)
st.markdown("""
<style>
    .orange-text { color: #FF5722 !important; }
    .stProgress > div > div > div > div { background-color: #FF5722; }
    
    /* Terminal Style Box */
    .terminal-box {
        background-color: #0d1117;
        border: 1px solid #FF5722;
        padding: 20px;
        border-radius: 5px;
        font-family: 'Courier New', Courier, monospace;
        margin-bottom: 20px;
        box-shadow: 0 0 10px rgba(255, 87, 34, 0.2);
    }
    .terminal-header {
        color: #FF5722;
        border-bottom: 1px solid #333;
        padding-bottom: 5px;
        margin-bottom: 10px;
        font-size: 0.9rem;
    }
    .cmd-text {
        color: #00FF00; /* Classic Terminal Green for inputs */
    }
</style>
""", unsafe_allow_html=True)

# 3. HEADER SECTION
st.markdown("<h1 style='text-align: center; color: #FF5722;'>THE PHANTOM</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic;'>\"Trust nothing. Verify everything. Manipulate the logic.\"</p>", unsafe_allow_html=True)
st.write("---")

# 4. PROFILE & STATS
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    # Character Image (Ensure aiden.jpg exists)
    st.image("images/aiden.jpg", caption="Cyber Samurai (The Researcher)", use_container_width=True)
    
    # Archetype Description
    st.markdown("""
    <div style="background-color: #111; padding: 15px; border-radius: 10px; border: 1px solid #FF5722; text-align: center;">
        <h4 class="orange-text">ARCHETYPE</h4>
        <p style="font-size: 0.9rem;">The Security Researcher</p>
        <hr>
        <p style="font-size: 0.8rem; color: gray;">
        Specializes in Web Application Security, Logic Flaw detection, and Cryptographic analysis. Documenting the journey from script kiddie to Samurai.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("<h3 class='orange-text'>🔓 SYSTEM ACCESS LEVEL</h3>", unsafe_allow_html=True)
    
    # Skill Bars - Updated for Burp Suite & Crypto
    st.write("**Web App Security (Burp Suite)**")
    st.progress(92)
    
    st.write("**Cryptography & History (Enigma/AES)**")
    st.progress(85)
    
    st.write("**Python Tool Development**")
    st.progress(88)
    
    st.write("**Kali Linux & Terminal Ops**")
    st.progress(90)

    st.write("")
    st.markdown("<h3 class='orange-text'>📡 HACKING TOOLS</h3>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        st.info("**👁️ Interception**\n\nUsing Burp Suite Proxy to capture requests and manipulate parameters in real-time.")
    with c2:
        st.info("**🔓 Encryption**\n\nDeveloping custom Python scripts to simulate Enigma machines and break classical ciphers.")

# 5. MISSION LOG (Security Projects)
st.write("---")
st.markdown("<h2 style='text-align: center;'>💻 TERMINAL LOGS (Projects)</h2>", unsafe_allow_html=True)

# Project 1: Burp Suite Logic Hack
with st.container():
    st.markdown("""
    <div class="terminal-box">
        <div class="terminal-header">root@kali:~/projects/istore_hack#</div>
        <h3 class="orange-text">💸 Parameter Manipulation (iStore Lab)</h3>
        <p>A demonstration of Business Logic Vulnerabilities in e-commerce platforms.</p>
        <p><span class="cmd-text">➜ exploit:</span> Intercepted POST requests to modify item price from $3499 to $1 before payment processing.</p>
        <p><span class="cmd-text">➜ tech_stack:</span> Burp Suite Community, Chromium, Local Flask Server.</p>
    </div>
    """, unsafe_allow_html=True)

# Project 2: Crypto Lab
with st.container():
    st.markdown("""
    <div class="terminal-box">
        <div class="terminal-header">root@kali:~/projects/crypto_lab#</div>
        <h3 class="orange-text">🔐 Cyber Samurai Crypto Lab</h3>
        <p>A GitHub repository exploring the math behind historical and modern encryption.</p>
        <p><span class="cmd-text">➜ features:</span> Python implementations of Caesar Cipher, Enigma Machine simulation, and AES file lockers.</p>
        <p><span class="cmd-text">➜ tech_stack:</span> Python 3, Cryptography Lib, Steganography Tools.</p>
    </div>
    """, unsafe_allow_html=True)

from PIL import Image, ImageOps # Ensure this is imported at the top of your file

# Helper function to resize images to a fixed standard (e.g., 500x400)
def load_fixed_image(image_path):
    try:
        img = Image.open(image_path)
        # This crops the image to 500x400 pixels from the center (smart crop)
        img = ImageOps.fit(img, (500, 400), Image.Resampling.LANCZOS)
        return img
    except Exception as e:
        return None

# 6. GALLERY / TERMINAL SCREENSHOTS
st.write("---")
st.markdown("<h3 style='text-align: center;'>📸 SURVEILLANCE FEED</h3>", unsafe_allow_html=True)

img_col1, img_col2, img_col3 = st.columns(3)

with img_col1:
    img = load_fixed_image("images/kalios.jpg")
    if img: st.image(img, caption="Target: Kalios")

with img_col2:
    img = load_fixed_image("images/command.jpg")
    if img: st.image(img, caption="Command Center")

with img_col3:
    img = load_fixed_image("images/crack.jpg")
    if img: st.image(img, caption="System Override")
st.write("")
st.write("")
# Back Button
if st.button("⬅️ RETURN TO BASE"):
    st.switch_page("main.py")