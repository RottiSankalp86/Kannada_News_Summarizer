# app.py

import streamlit as st
from summarizer import translate_kannada_to_english, summarize_english_text
from pdf_utils import extract_text_from_pdf

st.set_page_config(page_title="Kannada PDF News Summarizer", layout="centered")
st.title("📄 Kannada News PDF Summarizer")

uploaded_pdf = st.file_uploader("Upload a Kannada News PDF", type=["pdf"])

if uploaded_pdf is not None:
    with st.spinner("📖 Extracting text from PDF..."):
        kannada_text = extract_text_from_pdf(uploaded_pdf)

    if not kannada_text:
        st.warning("No text found in the uploaded PDF.")
    else:
        st.subheader("🔍 Extracted Kannada Text")
        st.text_area("Preview", kannada_text, height=200)

        with st.spinner("🌐 Translating to English..."):
            english_text = translate_kannada_to_english(kannada_text)
        st.success("✅ Translation Complete")
        st.text_area("📝 Translated English", english_text, height=200)

        with st.spinner("🧠 Summarizing..."):
            summary = summarize_english_text(english_text)
        st.success("✅ Summarization Complete")
        st.markdown("### 📌 Summary")
        st.info(summary)
