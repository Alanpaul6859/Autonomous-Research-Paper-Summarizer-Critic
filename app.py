import streamlit as st
from parser import extract_text_from_pdf
from summarizer import generate_summary
from critic import critique_paper

st.title("📄 Research Paper Summarizer + Critic")

uploaded_file = st.file_uploader("Upload Research Paper (PDF)", type="pdf")

if uploaded_file:
    text = extract_text_from_pdf(uploaded_file)

    st.subheader("Summary")
    summary = generate_summary(text)
    st.write(summary)

    st.subheader("Critique")
    critique = critique_paper(text)
    st.json(critique)
