import streamlit as st
import random
import time

st.set_page_config(page_title="Akriti 💘", page_icon="💘", layout="centered")

# ------------------- CLEAN STYLING -------------------
st.markdown("""
<style>

/* Clean light background */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #fff5f9;
}

/* Card styling */
.val-card {
  border-radius: 24px;
  padding: 40px;
  background: white;
  box-shadow: 0 20px 50px rgba(0,0,0,0.08);
  border: 1px solid rgba(0,0,0,0.05);
}

/* Text styling */
.title {
  font-size: 2.4rem;
  font-weight: 900;
  text-align: center;
}

.subtitle {
  font-size: 1.1rem;
  text-align: center;
  opacity: 0.8;
}

.big-question {
  font-size: 1.4rem;
  font-weight: 700;
  text-align: center;
  margin-top: 20px;
}

.small {
  text-align: center;
  opacity: 0.6;
  font-size: 0.9rem;
}

.block-container {
    max-width: 720px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Confetti burst */
@keyframes fall {
  0% { transform: translateY(-10vh) rotate(0deg); opacity: 1; }
  100% { transform: translateY(110vh) rotate(720deg); opacity: 0; }
}

.confetti-wrap {
  position: fixed;
  inset: 0;
  z-index: 9999;
  pointer-events: none;
}

.confetti-piece {
  position: absolute;
  top: -10vh;
  width: 10px;
  height: 18px;
  border-radius: 4px;
  animation: fall linear forwards;
}

</style>
""", unsafe_allow_html=True)

# ------------------- SESSION STATE -------------------
if "accepted" not in st.session_state:
    st.session_state.accepted = False
if "no_count" not in st.session_state:
    st.session_state.no_count = 0
if "no_key" not in st.session_state:
    st.session_state.no_key = 0
if "burst" not in st.session_state:
    st.session_state.burst = False

her_name = "Akriti Grover"
place = "Daylesford"
day = "Valentine’s Day"

# ------------------- CONFETTI FUNCTION -------------------
def confetti_overlay():
    colours = ["#ff4da6", "#ff66cc", "#d633ff", "#a64dff", "#ffe066"]
    pieces = []
    for i in range(60):
        left = random.randint(0, 100)
        delay = random.uniform(0, 0.5)
        duration = random.uniform(1.8, 3.2)
        colour = random.choice(colours)
        pieces.append(
            f"<div class='confetti-piece' style='left:{left}vw;"
            f"background:{colour};"
            f"animation-duration:{duration}s;"
            f"animation-delay:{delay}s;'></div>"
        )

    st.markdown(
        "<div class='confetti-wrap'>" + "".join(pieces) + "</div>",
        unsafe_allow_html=True
    )

# ------------------- MAIN CARD -------------------
st.markdown('<div class="val-card">', unsafe_allow_html=True)

if not st.session_state.accepted:

    st.markdown(f'<div class="title">Akriti Grover 💘</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">I have something extremely important to ask you.</div>', unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
### Some Important Facts:
- You are ridiculously cute.
- You make my life better.
- I would 100% share my chips with you.
- I like you. A lot. Possibly an unreasonable amount.
""")

    st.markdown(f'<div class="big-question">Will you be my Valentine and go to {place} with me on {day}? 🌹</div>', unsafe_allow_html=True)

    st.markdown("")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("YES 💘 (duh)", use_container_width=True):
            st.session_state.accepted = True
            st.session_state.burst = True
            st.balloons()
            st.rerun()

    with col2:
        no_labels = [
            "No 🙈",
            "Are you sure? 😳",
            "Akriti pls 🥺",
            "But Daylesford 🥲",
            "You Suck 😌",
        ]
        label = no_labels[min(st.session_state.no_count, len(no_labels) - 1)]
        if st.button(label, key=f"no_{st.session_state.no_key}", use_container_width=True):
            st.session_state.no_count += 1
            st.session_state.no_key += 1
            st.toast("That button seems incorrect.")
            st.rerun()

    st.markdown("<p class='small'>P.S. The 'No' button is mostly decorative.</p>", unsafe_allow_html=True)

else:

    if st.session_state.burst:
        confetti_overlay()
        time.sleep(1.2)
        st.session_state.burst = False
        st.rerun()

    st.markdown('<div class="title">SHE SAID YES!!! 🥹💘</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">I am officially the luckiest human alive.</div>', unsafe_allow_html=True)

    st.markdown("### 💞 Our Daylesford Getaway 💞")
    st.write("🚗 Scenic drive together")
    st.write("☕ Café hopping")
    st.write("🌿 Cute countryside strolls")
    st.write("💘 Me being extremely grateful")

    if st.button("Reset (for dramatic replays)", use_container_width=True):
        st.session_state.accepted = False
        st.session_state.no_count = 0
        st.session_state.no_key = 0
        st.session_state.burst = False
        st.rerun()

st.markdown("</div>", unsafe_allow_html=True)

st.caption("Made with 💘 and a slightly excessive amount of confidence.")
