"""Streamlit interface for extractive and abstractive text summarization."""
import streamlit as st
from summarizer import summarize_extractive, summarize_abstractive

st.set_page_config(page_title="Text Summarizer", page_icon="📝")
st.title("AI Text Summarizer")
st.caption("Educational demo: extractive summarization works offline; abstractive mode downloads an NLP model on first run.")
text = st.text_area("Paste text to summarize", height=240)
mode = st.selectbox("Method", ["Extractive", "Abstractive"])
if mode == "Extractive":
    sentences = st.slider("Number of sentences", 1, 10, 3)
if st.button("Summarize"):
    if not text.strip():
        st.warning("Enter some text first.")
    else:
        try:
            with st.spinner("Generating summary..."):
                summary = (summarize_extractive(text, sentences)
                           if mode == "Extractive" else summarize_abstractive(text))
            st.subheader("Summary")
            st.write(summary)
        except Exception as exc:
            st.error(f"Summarization failed: {exc}")
