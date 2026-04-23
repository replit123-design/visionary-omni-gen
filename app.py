import streamlit as st
from gtts import gTTS

st.set_page_config(page_title="Visionary Omni-gen", layout="centered")

st.title("🚀 Visionary Omni-gen N-N AI")
st.write("Welcome Asif! Building the world's first mobile-ready AI.")

prompt = st.text_input("Enter your idea (English):")

if st.button("Generate & Listen"):
    if prompt:
        st.info("Creating magic...")
        story_text = f"This is an AI generated vision of {prompt}. Designed in Asif's visionary studio."
        tts = gTTS(text=story_text, lang='en')
        tts.save("story.mp3")
        st.success("Done!")
        st.audio("story.mp3")
    else:
        st.warning("Please type something first!")

st.caption("Developed by #AI-STUDIO-ASIF-P16")
