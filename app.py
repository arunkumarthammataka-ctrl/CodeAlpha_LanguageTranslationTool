import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="centered")

st.title("🌐 Language Translation Tool")
st.write("CodeAlpha Artificial Intelligence Internship — Task 1")

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
}

mymemory_codes = {
    "en": "en-US",
    "te": "te-IN",
    "hi": "hi-IN",
    "ta": "ta-IN",
    "kn": "kn-IN",
    "ml": "ml-IN",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ja": "ja-JP",
    "ko": "ko-KR",
}

col1, col2 = st.columns(2)
with col1:
    source_lang_name = st.selectbox("Source Language", list(languages.keys()), index=0)
with col2:
    target_lang_name = st.selectbox("Target Language", list(languages.keys()), index=1)

text_to_translate = st.text_area("Enter text to translate:", height=150, placeholder="Type something here...")

if st.button("Translate", type="primary"):
    if not text_to_translate.strip():
        st.warning("Please enter some text first.")
    elif source_lang_name == target_lang_name:
        st.info(text_to_translate)
    else:
        source_code = languages[source_lang_name]
        target_code = languages[target_lang_name]
        try:
            # First try MyMemoryTranslator (no rate-limit issues)
            translated_text = MyMemoryTranslator(
                source=mymemory_codes[source_code],
                target=mymemory_codes[target_code]
            ).translate(text_to_translate)
            st.subheader("Translated Text:")
            st.success(translated_text)
        except Exception:
            try:
                # Fallback to GoogleTranslator
                translated_text = GoogleTranslator(
                    source=source_code,
                    target=target_code
                ).translate(text_to_translate)
                st.subheader("Translated Text:")
                st.success(translated_text)
            except Exception as e:
                st.error(f"Translation failed: {e}")
