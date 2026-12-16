
import streamlit as st
from pathlib import Path
from utils.quiz_data import SISTER_QUIZ

st.set_page_config(
    page_title="Sister Quiz | ASS...H",
    page_icon="🧠",
    layout="wide"
)

# Load styling
css_path = Path(__file__).parent.parent / "assets" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

# Initialize game
if "sisters" not in st.session_state:
    st.session_state.sisters = [
        "Sharu",
        "choti",
        "aish"
    ]

if "quiz_scores" not in st.session_state:
    st.session_state.quiz_scores = {}

if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False

st.markdown(
    '<div class="main-title">Sister Quiz 🧠</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        Let's see who knows everyone best! 💗
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

# Show quiz instructions
st.markdown("""
<div class="welcome-card">
    <h2>Welcome to the Sister Challenge! 🌸</h2>
    <p>Each sister gets one turn.</p>
    <p>Answer all questions and earn points.</p>
    <p>Every correct answer = 1 point.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# Get next player
sisters = st.session_state.sisters
scores = st.session_state.quiz_scores

if not st.session_state.quiz_finished:

    remaining_players = [
        sister for sister in sisters
        if sister not in scores
    ]

    if remaining_players:

        current_player = remaining_players[0]

        st.subheader(f"💖 {current_player}'s Turn")

        st.progress(
            len(scores) / len(sisters),
            text=f"{len(scores)} of {len(sisters)} sisters completed"
        )

        st.info(
            "Don't peek at another sister's answers! 🤫"
        )

        with st.form(key=f"quiz_form_{current_player}"):

            for i, q in enumerate(SISTER_QUIZ):

                st.markdown(
                    f"### Question {i + 1} 🌷"
                )

                st.write(q["question"])

                st.radio(
                    "Choose your answer:",
                    q["options"],
                    key=f"answer_{current_player}_{i}"
                )

                st.write("")

            submitted = st.form_submit_button(
                "Submit My Answers 💕",
                use_container_width=True
            )

            if submitted:

                score = 0
                answers = []

                for i, q in enumerate(SISTER_QUIZ):

                    selected = st.session_state[
                        f"answer_{current_player}_{i}"
                    ]

                    answers.append(selected)

                    if selected == q["answer"]:
                        score += 1

                st.session_state.quiz_scores[
                    current_player
                ] = {
                    "score": score,
                    "answers": answers
                }

                st.rerun()

    else:
        st.session_state.quiz_finished = True
        st.rerun()

# Final results
if st.session_state.quiz_finished:

    st.balloons()

    st.markdown(
        '<div class="welcome-card">'
        '<h1>🎉 Quiz Completed!</h1>'
        '<h2>Our Sister Champions 💗</h2>'
        '</div>',
        unsafe_allow_html=True
    )

    leaderboard = sorted(
        st.session_state.quiz_scores.items(),
        key=lambda x: x[1]["score"],
        reverse=True
    )

    st.subheader("🏆 Final Leaderboard")

    for rank, (name, result) in enumerate(
        leaderboard, start=1
    ):

        score = result["score"]

        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        else:
            medal = "🥉"

        st.markdown(
            f"""
            <div class="sister-card">
                <h2>{medal} {name}</h2>
                <h3>{score} / {len(SISTER_QUIZ)} Points</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

    highest_score = leaderboard[0][1]["score"]

    winners = [
        name for name, result in leaderboard
        if result["score"] == highest_score
    ]

    if len(winners) == 1:
        st.success(
            f"👑 The Sister Quiz Champion is {winners[0]}!"
        )
    else:
        st.success(
            "👑 It's a tie! Congratulations to "
            + ", ".join(winners)
            + "!"
        )

    st.write("")

    if st.button("🔄 Play Again", use_container_width=True):

        st.session_state.quiz_scores = {}
        st.session_state.quiz_finished = False

        for sister in sisters:
            for i in range(len(SISTER_QUIZ)):
                key = f"answer_{sister}_{i}"
                if key in st.session_state:
                    del st.session_state[key]

        st.rerun()
