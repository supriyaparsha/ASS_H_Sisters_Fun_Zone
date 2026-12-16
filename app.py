
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="ASS...H | Sisters Fun Zone",
    page_icon="🎀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

# Initialize sisters
if "sisters" not in st.session_state:
    st.session_state.sisters = [
        "Sharu",
        "choti",
        "aish"
    ]

st.markdown(
    '<div class="main-title">ASS...H 🎀</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Three sisters, endless memories! 💗</div>',
    unsafe_allow_html=True
)

st.write("")

st.markdown("""
<div class="welcome-card">
    <h2>Welcome to our little world! 🌸</h2>
    <p>
    A special place made for three sisters.
    Play together, challenge each other,
    laugh together and make beautiful memories.
    </p>
    <h3>Let's make today fun! ✨</h3>
</div>
""", unsafe_allow_html=True)

st.write("")
st.subheader("💕 Meet the Sisters")

col1, col2, col3 = st.columns(3)

profiles = [
    ("👑", "Sharu", "The Queen"),
    ("🦋", "choti", "The Dreamer"),
    ("🌷", "aish", "The Sunshine")
]

for col, profile in zip([col1, col2, col3], profiles):
    emoji, name, title = profile

    with col:
        st.markdown(f"""
        <div class="sister-card">
            <div style="font-size:45px">{emoji}</div>
            <h3>{name}</h3>
            <p>{title}</p>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.subheader("🎮 Our Fun Activity")

st.markdown("""
<div class="activity-card">
    <h2>🧠 The Sister Quiz</h2>
    <p>How well do you know each other?</p>
    <p>Answer questions, collect points and
    become the ultimate sister champion!</p>
</div>
""", unsafe_allow_html=True)

st.info(
    "Open 'Sister Quiz' from the sidebar to start playing!"
)

st.sidebar.markdown("## 🎀 ASS...H")
st.sidebar.caption("Our little happy place 💗")
st.sidebar.write("Three sisters. One bond.")

st.write("")
st.write("")
st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;">
        <h2 style="color:#d477a8;">
            One Last Surprise... 🎀
        </h2>
        <p style="color:#92739e;">
            Click below for a little reminder! 💗
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if st.button("💌 Open Your Surprise 💌", use_container_width=True):

    st.balloons()
    st.snow()

    st.markdown(
        """
        <div style="
            background:linear-gradient(135deg,#ffe0ef,#eadcff,#dff8f0);
            padding:40px 20px;
            border-radius:25px;
            text-align:center;
            border:3px solid #f5b8d5;
            box-shadow:0 8px 25px #e8c4dc;
        ">
            <h1 style="font-size:55px;">💗 💕 💖</h1>
            <h1 style="color:#d45b98;">
                I LOVE YOU SISTERS!
            </h1>
            <h2 style="color:#a678b8;">
                Forever and Always 🥹
            </h2>
            <p style="font-size:22px;">
                No matter what happens,
                we will always have each other.
            </p>
            <h1>💞 💘 💗 💝 💞</h1>
            <p style="color:#a45c8a;">
                With lots of love, always! 🌸
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

