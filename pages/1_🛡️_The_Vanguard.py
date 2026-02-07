import streamlit as st
from PIL import Image

# 1. PAGE CONFIG
st.set_page_config(page_title="The Vanguard | Leadership", page_icon="🛡️", layout="wide")

# 2. LOAD CSS (Keep this as is)
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Custom CSS for Gold Theme
st.markdown("""
<style>
    .gold-text { color: #DAA520 !important; }
    .stProgress > div > div > div > div { background-color: #DAA520; }
    .mission-box {
        background-color: rgba(218, 165, 32, 0.1);
        border-left: 5px solid #DAA520;
        padding: 20px;
        border-radius: 5px;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# 3. HEADER SECTION
st.markdown("<h1 style='text-align: center; color: #DAA520;'>THE VANGUARD</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic;'>\"It is we who give meaning to the lives of our comrades!\"</p>", unsafe_allow_html=True)
st.write("---")

# 4. PROFILE & STATS
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    # --- EDIT HERE: YOUR IMAGE ---
    # Make sure you have a photo named 'erwin.jpg' in your images folder, or change the name here.
    st.image("images/erwin.jpg", caption="Commander Erwin Smith", use_container_width=True)
    
    # --- EDIT HERE: YOUR ARCHETYPE ---
    st.markdown("""
    <div style="background-color: #111; padding: 15px; border-radius: 10px; border: 1px solid #DAA520; text-align: center;">
        <h4 class="gold-text">ARCHETYPE</h4>
        <p style="font-size: 0.9rem;">The High Commander</p>
        <hr>
        <p style="font-size: 0.8rem; color: gray;">
        Specializes in high-stakes decision making, crowd control, and strategic resource management.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("<h3 class='gold-text'>⚡ POWER LEVELS</h3>", unsafe_allow_html=True)
    
    # --- EDIT HERE: YOUR SKILL LEVELS (0 to 100) ---
    st.write("**Leadership & Command**") 
    st.progress(95) # Change 95 to your level
    
    st.write("**Public Speaking**")
    st.progress(90) # Change 90 to your level
    
    st.write("**Crisis Management**")
    st.progress(85) # Change 85 to your level
    
    st.write("**Strategic Planning**")
    st.progress(88) # Change 88 to your level

    st.write("")
    st.markdown("<h3 class='gold-text'>🛡️ SPECIAL ABILITIES</h3>", unsafe_allow_html=True)
    
    # --- EDIT HERE: YOUR SOFT SKILLS ---
    c1, c2 = st.columns(2)
    with c1:
        st.info("**📢 The Rallying Cry**\n\nAbility to motivate large teams and maintain morale during high-pressure deadlines.")
    with c2:
        st.info("**♟️ Tactical Vision**\n\nIdentifying bottlenecks in workflow and deploying resources effectively.")


# Experience 3: Scouting Leadership
with st.container():
    st.markdown("""
    <div class="mission-box">
        <h3 class="green-text">⚜️ Rover Scout Leader | IPSC Rover Scout Group</h3>
        <p><b>Duration:</b> 2019 - 2021 | <b>Team Size:</b> 31 Scouts</p>
        <ul>
            <li>Led and mentored a team of 31 scouts, fostering leadership skills and community service values.</li>
            <li>Commanded parade teams during annual sports events and organized various extracurricular scouting activities on campus.</li>
            <li>Coordinated logistical support for camping trips and specialized training workshops.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Experience 4: BNCC Leadership
with st.container():
    st.markdown("""
    <div class="mission-box">
        <h3 class="green-text">🎖️ Cadet (Contigent Commander) | BNCC</h3>
        <p><b>Role:</b> Contingent Leader</p>
        <ul>
            <li>Led a contingent of 10 cadets in disciplined weekly parades and drills.</li>
            <li>Responsible for training junior cadets in protocol, fitness, and basic military skills.</li>
            <li>Ensured maintenance of firearms and adherence to BNCC regulations during campus events.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    # Experience 4: BNCC Leadership
with st.container():
    st.markdown("""

    <div class="mission-box">
        <h3 class="green-text">📸 President | BAIUST Photography Club</h3>
        <p><b>Role:</b> President | <b>Team Size:</b> 25+ Members</p>
        <ul>
            <li><b>Club Leadership:</b> Led a team of photographers to provide official media coverage for all major university events and convocations.</li>
            <li><b>Event Management:</b> Organized intra-university photography exhibitions and "Photo-Walk" expeditions.</li>
            <li><b>Mentorship:</b> Conducted workshops on DSLR mechanics, composition rules, and post-processing (Lightroom/Photoshop) for junior members.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)


# 6. GALLERY
st.write("---")
st.markdown("<h3 style='text-align: center;'>📸 FIELD OPERATIONS</h3>", unsafe_allow_html=True)

img_col1, img_col2, img_col3 = st.columns(3)
with img_col1:
    # Replace with st.image("images/your_photo_1.jpg")
   st.image("images/bncc.jpg")
with img_col2:
   st.image("images/BNEP2025.jpg")
with img_col3:
   st.image("images/BPCclub.jpg")

st.write("")
st.write("")
# Back Button
if st.button("⬅️ RETURN TO BASE"):
    st.switch_page("main.py")