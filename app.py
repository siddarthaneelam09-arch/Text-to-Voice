import streamlit as st
from gtts import gTTS
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="AI Text to Voice",
    page_icon="🔊",
    layout="centered"
)

# Application title
st.title("🔊 AI Text to Voice Converter")
st.write("Convert your text into natural-sounding speech using AI.")

# Language selection
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja"
}

language = st.selectbox(
    "Select Language",
    list(languages.keys())
)

# Text input
text = st.text_area(
    "Enter your text here:",
    height=200,
    placeholder="Type something you want to convert into speech..."
)

# Speech speed
slow = st.checkbox("Speak slowly")

# Generate speech
if st.button("Generate Voice 🔊", type="primary"):

    if not text.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            with st.spinner("Generating voice..."):

                tts = gTTS(
                    text=text,
                    lang=languages[language],
                    slow=slow
                )

                audio_file = BytesIO()
                tts.write_to_fp(audio_file)
                audio_file.seek(0)

            st.success("Voice generated successfully!")

            # Audio player
            st.subheader("Generated Audio")

            st.audio(
                audio_file.getvalue(),
                format="audio/mp3"
            )

            # Download button
            st.download_button(
                label="Download MP3",
                data=audio_file.getvalue(),
                file_name="generated_voice.mp3",
                mime="audio/mpeg"
            )

        except Exception as e:
            st.error(f"Error generating voice: {e}")

st.markdown("---")
st.caption("AI Text to Voice | Built with Python, Streamlit and gTTS")