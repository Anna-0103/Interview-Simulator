"""Streamlit entry point. Run: streamlit run streamlit_app.py."""
import os
from datetime import datetime, timezone

import streamlit as st

from server import advance


st.set_page_config(page_title="AI Interview Practice", page_icon="🌿", layout="centered")

st.markdown("""
<style>
.stApp {background: #f5f6f0; color: #203d34;}
[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 850px; padding-top: 3rem; padding-bottom: 4rem;}
h1, h2, h3 {color: #173f32 !important; letter-spacing: -.035em;}
.practice-hero {padding: 2rem 0 1.4rem;}
.practice-kicker {font-size: .73rem; font-weight: 700; letter-spacing: .18em;
 text-transform: uppercase; color: #557665; margin-bottom: 1rem;}
.practice-hero h1 {font-size: clamp(2.5rem, 6vw, 4rem); line-height: 1.08;
 margin: 0 0 1rem; font-weight: 750;}
.practice-intro {max-width: 560px; font-size: 1.08rem; line-height: 1.7; color: #607167;}
.practice-badges {display: flex; flex-wrap: wrap; gap: .55rem; margin-top: 1.3rem;}
.practice-badges span {border: 1px solid #d5e0d4; border-radius: 999px;
 background: #edf2e8; color: #3d604d; padding: .35rem .8rem; font-size: .8rem;}
.practice-progress {display: flex; gap: .5rem; margin: .4rem 0 1.6rem;}
.practice-step {flex: 1; border-top: 4px solid #dce5d8; padding-top: .6rem;
 color: #6a796f; font-size: .78rem;}
.practice-step.active {border-color: #34745a; color: #23513e; font-weight: 650;}
[data-testid="stChatMessage"] {background: #fff; border: 1px solid #dce5d8;
 border-radius: 18px; padding: 1.3rem; margin-bottom: 1rem;}
[data-testid="stChatMessage"] p {line-height: 1.75;}
[data-testid="stForm"] {background: #fff; border: 1px solid #dce5d8;
 border-radius: 18px; padding: 1.4rem; margin-top: 1rem;}
div[data-baseweb="textarea"] {background: #fafbf7; border-radius: 12px;}
textarea {min-height: 155px; color: #203d34 !important;}
.stButton button, .stDownloadButton button, .stFormSubmitButton button {
 border-radius: 10px; min-height: 2.8rem; padding-left: 1.25rem;
 padding-right: 1.25rem; font-weight: 600;}
button[kind="primary"], button[kind="primaryFormSubmit"] {
 background: #245c45; border-color: #245c45; color: #fff;}
button[kind="primary"]:hover, button[kind="primaryFormSubmit"]:hover {
 background: #174630; border-color: #174630; color: #fff;}
button:focus-visible, textarea:focus-visible {outline: 3px solid #be933d !important;
 outline-offset: 3px;}
.practice-footer {border-top: 1px solid #dce5d8; margin-top: 2.5rem;
 padding-top: 1rem; color: #6c7b70; font-size: .78rem; line-height: 1.65;}
@media (max-width: 640px) {
 .block-container {padding-top: 1rem; padding-left: 1.2rem; padding-right: 1.2rem;}
 .practice-hero {padding-top: 1rem;}
 [data-testid="stChatMessage"], [data-testid="stForm"] {padding: 1rem;}
}
</style>
""", unsafe_allow_html=True)

# Secrets stay in server-side configuration, never in the browser or transcript.
# Environment variables also support local development without a secrets file.
for setting in ("GEMINI_API_KEY", "GEMINI_MODEL"):
    try:
        value = st.secrets.get(setting)
    except FileNotFoundError:
        value = None
    if value:
        os.environ[setting] = str(value)

st.markdown("""
<div class="practice-hero">
 <div class="practice-kicker">AI interview practice · Business &amp; accounting</div>
 <h1>Think clearly.<br>Answer with confidence.</h1>
 <p class="practice-intro">A little practice goes a long way. Explore two AI
 questions, explain your thinking, and leave with personal feedback.</p>
 <div class="practice-badges"><span>Two questions</span><span>At your own pace</span>
 <span>Feedback at the end</span></div>
</div>
""", unsafe_allow_html=True)
st.caption("Your answers are sent to Google's Gemini API. Avoid sharing sensitive information.")

if not os.environ.get("GEMINI_API_KEY"):
    st.error("Add GEMINI_API_KEY in this app's Streamlit Secrets settings before starting.")
    st.stop()

if "interview" not in st.session_state:
    st.session_state.interview = {"stage": 0, "messages": []}

session = st.session_state.interview

stage = session["stage"]
steps = [("01 · Understanding", stage >= 1),
         ("02 · Application", stage >= 2),
         ("03 · Your feedback", stage >= 3)]
st.markdown('<div class="practice-progress">' + ''.join(
    '<div class="practice-step' + (' active' if active else '') + '">'
    + label + '</div>' for label, active in steps
) + '</div>', unsafe_allow_html=True)

if session["stage"] == 0:
    st.subheader("Ready when you are.")
    st.write("Start with a question on AI fundamentals, then apply your knowledge to a business situation.")
    if st.button("Start interview", type="primary"):
        try:
            with st.spinner("Interviewer is thinking…"):
                advance(session)
        except RuntimeError as error:
            st.error(str(error))
        else:
            st.rerun()
else:
    for message in session["messages"]:
        with st.chat_message(message["role"], avatar="✦" if message["role"] == "assistant" else "👤"):
            st.caption("INTERVIEWER" if message["role"] == "assistant" else "YOUR ANSWER")
            st.write(message["content"])

    if session["stage"] < 3:
        st.caption(f"Question {session['stage']} of 2 — your turn.")
        with st.form(f"answer_form_{session['stage']}"):
            answer = st.text_area("Your answer", max_chars=8000,
                                  placeholder="Take your time. Explain the idea in your own words and add an example if it helps.",
                                  key=f"answer_{session['stage']}")
            submitted = st.form_submit_button("Submit answer", type="primary")
        if submitted:
            if not answer.strip():
                st.error("Please enter an answer.")
            else:
                try:
                    with st.spinner("Interviewer is thinking…"):
                        advance(session, answer.strip())
                except (RuntimeError, ValueError) as error:
                    # advance preserves the conversation when a model request fails.
                    st.error(str(error))
                else:
                    st.rerun()
    else:
        st.success("Practice complete. Take a moment to review what went well and what to revisit.")
        transcript = "# AI interview transcript\n\n"
        transcript += datetime.now(timezone.utc).isoformat() + "\n\n"
        transcript += "\n\n".join(
            "## " + ("Candidate" if m["role"] == "user" else "Interviewer")
            + "\n\n" + m["content"] for m in session["messages"]
        )
        st.download_button("Download transcript", transcript,
                           file_name="website-interview.md", mime="text/markdown")

    if st.button("Start new interview"):
        st.session_state.interview = {"stage": 0, "messages": []}
        for key in ("answer_1", "answer_2"):
            st.session_state.pop(key, None)
        st.rerun()

st.markdown('<div class="practice-footer">Built for thoughtful practice. AI feedback can be incorrect; '
            'check your course materials.<br>Your progress is kept in this session. '
            'Download your transcript when you finish.</div>', unsafe_allow_html=True)
