"""Streamlit entry point. Run: streamlit run streamlit_app.py."""
import os
from datetime import datetime, timezone

import streamlit as st

from server import advance


st.set_page_config(page_title="AI Interview Practice", page_icon="💬")

# Secrets stay in server-side configuration, never in the browser or transcript.
# Environment variables also support local development without a secrets file.
for setting in ("GEMINI_API_KEY", "GEMINI_MODEL"):
    try:
        value = st.secrets.get(setting)
    except FileNotFoundError:
        value = None
    if value:
        os.environ[setting] = str(value)

st.title("AI Interview Practice")
st.write("Two questions. One at a time. Personal feedback when you finish.")
st.caption("Your answers are sent to Google's Gemini API. AI feedback can be incorrect.")

if not os.environ.get("GEMINI_API_KEY"):
    st.error("Add GEMINI_API_KEY in this app's Streamlit Secrets settings before starting.")
    st.stop()

if "interview" not in st.session_state:
    st.session_state.interview = {"stage": 0, "messages": []}

session = st.session_state.interview

if session["stage"] == 0:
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
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if session["stage"] < 3:
        st.caption(f"Question {session['stage']} of 2 — your turn.")
        with st.form(f"answer_form_{session['stage']}"):
            answer = st.text_area("Your answer", max_chars=8000,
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
        st.success("Interview complete. Review your feedback above.")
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
