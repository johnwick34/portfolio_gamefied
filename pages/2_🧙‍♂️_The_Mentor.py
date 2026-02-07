import streamlit as st

# 1. PAGE CONFIG
st.set_page_config(page_title="The Mentor | Teaching", page_icon="🧙‍♂️", layout="wide")

# 2. LOAD CSS
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Custom CSS for this page specifically (Green Theme)
st.markdown("""
<style>
    .green-text { color: #4CAF50 !important; }
    .stProgress > div > div > div > div { background-color: #4CAF50; }
    .mission-box {
        background-color: rgba(76, 175, 80, 0.1);
        border-left: 5px solid #4CAF50;
        padding: 20px;
        border-radius: 5px;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# 3. HEADER SECTION
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>THE MENTOR</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic;'>\"The next generation will always surpass the previous one. It's one of the never-ending cycles of life.\"</p>", unsafe_allow_html=True)
st.write("---")

# 4. PROFILE & STATS
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    # Character Image (Ensure kakashi.jpg exists)
    st.image("images/kakashi.jpg", caption="Sensei Kakashi Hatake", use_container_width=True)
    
    # Archetype Description
    st.markdown("""
    <div style="background-color: #111; padding: 15px; border-radius: 10px; border: 1px solid #4CAF50; text-align: center;">
        <h4 class="green-text">ARCHETYPE</h4>
        <p style="font-size: 0.9rem;">The Guide</p>
        <hr>
        <p style="font-size: 0.8rem; color: gray;">
        Master of breaking down complex concepts into simple, digestible lessons. Calm under pressure.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("<h3 class='green-text'>🧠 KNOWLEDGE STATS</h3>", unsafe_allow_html=True)
    
    # Skill Bars
    st.write("**Science Instruction**")
    st.progress(92)
    
    st.write("**Simplifying Complex Topics**")
    st.progress(95)
    
    st.write("**Patience & Empathy**")
    st.progress(100)
    
    st.write("**Curriculum Planning**")
    st.progress(85)

    st.write("")
    st.markdown("<h3 class='green-text'>⚡ JUTSU (Teaching Methods)</h3>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        st.info("**👁️ The Analytical Eye**\n\nQuickly identifying a student's weak points and adapting the teaching style to fit their learning pace.")
    with c2:
        st.info("**⚡ The Clarity Cut**\n\nRemoving jargon and confusion to explain difficult theories (like Quantum Physics) in plain English.")

# 5. MISSION LOG (Teaching Experience)
st.write("---")
st.markdown("<h2 style='text-align: center;'>📜 ACADEMIC SCROLLS</h2>", unsafe_allow_html=True)

# --- EXPERIENCE SECTION ---

# --- KAKASHI'S MISSION LOG (TECH & MENTORSHIP) ---
st.write("---")
st.markdown("<h2 style='text-align: center;'>📜 NINJA MISSIONS (Technical)</h2>", unsafe_allow_html=True)

# Experience 1: Peer Mentor (Cybersecurity)
with st.container():
    st.markdown("""
    <div class="mission-box">
        <h3 class="green-text">🎓 University Peer Mentor</h3>
        <p><b>Focus:</b> Cybersecurity & Programming Workshops</p>
        <ul>
            <li><b>Workshop Lead:</b> Conducted hands-on sessions on Network Security basics and Ethical Hacking tools.</li>
            <li><b>Curriculum Dev:</b> Developed interactive scenarios to teach threat detection and incident response to peers.</li>
            <li><b>Guidance:</b> Assisted juniors in debugging <b>C++</b> and <b>Python</b> assignments and provided career roadmap guidance.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Experience 2: ICT Tutor
with st.container():
    st.markdown("""
    <div class="mission-box">
        <h3 class="green-text">📚 Science & ICT Tutor</h3>
        <p><b>Subject:</b> ICT (C Programming) & English | <b>Students:</b> 20+</p>
        <ul>
            <li><b>Concept Simplification:</b> Simplified complex <b>C programming</b> logic and advanced English grammar for A-Level students.</li>
            <li><b>Performance Boost:</b> Improved student grade averages by ~30% through structured lesson plans.</li>
            <li><b>Assessment:</b> Created custom mock exams to simulate board examination pressure.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
# 6. GALLERY
st.write("---")
st.markdown("<h3 style='text-align: center;'>📸 CLASSROOM MOMENTS</h3>", unsafe_allow_html=True)

img_col1, img_col2, img_col3 = st.columns(3)
with img_col1:
    st.image("images/prof.jpg")
with img_col2:
    st.image("images/work.jpg")
with img_col3:
    st.image("images/mentoring.jpg")
   
st.write("")
st.write("")
# Back Button
if st.button("⬅️ RETURN TO BASE"):
    st.switch_page("main.py")