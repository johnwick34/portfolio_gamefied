import streamlit as st

# 1. PAGE CONFIG
st.set_page_config(page_title="The Architect | Development", page_icon="🛠️", layout="wide")

# 2. LOAD CSS
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Custom CSS for this page specifically (Blue Theme)
st.markdown("""
<style>
    .blue-text { color: #2196F3 !important; }
    .stProgress > div > div > div > div { background-color: #2196F3; }
    .mission-box {
        background-color: rgba(33, 150, 243, 0.1);
        border-left: 5px solid #2196F3;
        padding: 20px;
        border-radius: 5px;
        margin-bottom: 20px;
    }
    .tech-tag {
        display: inline-block;
        background-color: #1a1a1a;
        color: #2196F3;
        padding: 5px 10px;
        border-radius: 15px;
        font-size: 0.8rem;
        border: 1px solid #2196F3;
        margin-right: 5px;
        margin-bottom: 5px;
    }
</style>
""", unsafe_allow_html=True)

# 3. HEADER SECTION
st.markdown("<h1 style='text-align: center; color: #2196F3;'>THE ARCHITECT</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic;'>\"Sometimes you gotta run before you can walk.\"</p>", unsafe_allow_html=True)
st.write("---")

# 4. PROFILE & STATS
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    # Character Image (Ensure tony.jpg exists)
    st.image("images/tony.jpg", caption="Tony Stark (Iron Man)", use_container_width=True)
    
    # Archetype Description
    st.markdown("""
    <div style="background-color: #111; padding: 15px; border-radius: 10px; border: 1px solid #2196F3; text-align: center;">
        <h4 class="blue-text">ARCHETYPE</h4>
        <p style="font-size: 0.9rem;">The System Builder</p>
        <hr>
        <p style="font-size: 0.8rem; color: gray;">
        Obsessed with efficiency, automation, and building scalable solutions. Turns coffee into code.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("<h3 class='blue-text'>⚙️ TECH STACK (Armor Stats)</h3>", unsafe_allow_html=True)
    
    # Skill Bars
    st.write("**Python & Scripting**")
    st.progress(98)
    
    st.write("**Web Development (Django/Streamlit)**")
    st.progress(90)
    
    st.write("**Database Management (SQL)**")
    st.progress(85)
    
    st.write("**System Architecture**")
    st.progress(80)

    st.write("")
    st.markdown("<h3 class='blue-text'>🧬 SPECIAL ABILITIES</h3>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        st.info("**🤖 The Jarvis Protocol**\n\nAutomating repetitive tasks using Python scripts to increase personal productivity by 200%.")
    with c2:
        st.info("**🏗️ Full-Stack Vision**\n\nSeamlessly connecting backend logic with frontend user experience (like this site!).")

# 5. PROJECT BLUEPRINTS
# 5. PROJECT & PROFESSIONAL EXPERIENCE
st.write("---")
st.markdown("<h2 style='text-align: center;'>📂 PROJECT & PROFESSIONAL MILESTONES</h2>", unsafe_allow_html=True)

# Project 1: Cloud Life OS
with st.container():
    st.markdown("""
    <div class="mission-box">
        <h3 class="blue-text">☁️ Cloud Life OS (Personal Automation)</h3>
        <p><i>Building scalable, event-driven personal productivity systems.</i></p>
        <div>
            <span class="tech-tag">Python</span>
            <span class="tech-tag">GCP</span>
            <span class="tech-tag">API Integration</span>
            <span class="tech-tag">Git</span>
        </div>
        <br>
        <ul>
            <li>Engineered a serverless architecture on <b>Google Cloud Functions</b> to trigger workflows based on email events.</li>
            <li>Implemented <b>OAuth2.0</b> for secure API interactions with Google Calendar and Gmail.</li>
            <li>Managed codebase versioning and branching strategies using <b>Git/GitHub</b>.</li>
            <li><b>Impact:</b> Automated data synchronization, saving 45+ minutes of manual management daily.</li>
        </ul>
        <a href="#" style="color: #2196F3; text-decoration: none;">🔗 View on GitHub (Coming Soon)</a>
    </div>
    """, unsafe_allow_html=True)

# Project 2: Club Management
with st.container():
    st.markdown("""
    <div class="mission-box">
        <h3 class="blue-text">🏛️ University Club Portal (Full-Stack)</h3>
        <p><i>Developing secure, database-driven applications for user management.</i></p>
        <div>
            <span class="tech-tag">Django</span>
            <span class="tech-tag">PostgreSQL</span>
            <span class="tech-tag">SQL</span>
            <span class="tech-tag">Bootstrap</span>
        </div>
        <br>
        <ul>
            <li>Developed a full-stack web application using <b>Django</b>, optimizing backend queries for faster response times.</li>
            <li>Designed and normalized a <b>PostgreSQL database schema</b> to handle relationships between 500+ members, events, and registrations.</li>
            <li>Debugged production issues using <b>browser developer tools</b> and server logs.</li>
            <li><b>Impact:</b> Replaced manual spreadsheets, reducing administrative data errors by ~90%.</li>
        </ul>
                
    </div>
    """, unsafe_allow_html=True)

# 6. GALLERY / CODE SNIPPETS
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
    img = load_fixed_image("images/coding1.jpg")
    if img: st.image(img, caption="Target: Problems")

with img_col2:
    img = load_fixed_image("images/runnerup.jpg")
    if img: st.image(img, caption="Competition")

with img_col3:
    img = load_fixed_image("images/commit.jpg")
    if img: st.image(img, caption="commit")

st.write("")
st.write("")
# Back Button
if st.button("⬅️ RETURN TO BASE"):
    st.switch_page("main.py")