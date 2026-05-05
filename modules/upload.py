import streamlit as st

def render_upload_section():
    st.subheader("Candidate Resume Upload")
    uploaded_file = st.file_uploader("Upload candidate resume (PDF or DOCX)", type=["pdf", "docx"])
    return uploaded_file