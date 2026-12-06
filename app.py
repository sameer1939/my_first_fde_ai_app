
import os
import streamlit as st
from groq import Groq

# Easy settings: change these whenever you want
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

# Page settings
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖",
    layout="centered"
)

st.title(f"🤖 {APP_TITLE}")
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Choose what the AI should do
task = st.selectbox(
    "Choose your task",
    ["Summarize", "Translate", "Write"]
)

# Text input
user_text = st.text_area(
    "Enter your text here",
    placeholder="Type or paste your text...",
    height=180
)

# Translate language selection
if task == "Translate":
    language = st.selectbox(
        "Translate into",
        ["Hindi", "English"]
    )
else:
    language = None

# Go button
if st.button("Go", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        api_key = os.environ.get("GROQ_API_KEY")

        if not api_key:
            st.error(
                "Groq API key is missing. "
                "Please add GROQ_API_KEY in Render settings."
            )

        else:
            try:
                client = Groq(api_key=api_key)

                if task == "Summarize":
                    prompt = (
                        "Summarize the following text in simple language. "
                        "Keep only the important points:\n\n"
                        + user_text
                    )

                elif task == "Translate":
                    prompt = (
                        f"Translate the following text into {language}. "
                        "Keep the original meaning:\n\n"
                        + user_text
                    )

                else:
                    prompt = (
                        "Write clear, natural and useful content based "
                        "on the following request:\n\n"
                        + user_text
                    )

                with st.spinner("AI is working..."):
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    )

                answer = response.choices[0].message.content

                st.subheader("AI Answer")
                st.write(answer)

            except Exception:
                st.error(
                    "Something went wrong. Please try again later."
                )
