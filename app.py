import streamlit as st
from modules.upload import render_upload_section
from modules.preprocess import extract_text
from modules.feature_extract import extract_features
from modules.matching import match_job
from modules.shortlisting import add_to_shortlist

st.set_page_config(page_title="Submit Resume", page_icon="📄", layout="centered")

st.title("🚀 Career Portal")
st.write("Submit your resume for the active role.")

if "job_description" not in st.session_state:
    st.session_state.job_description = "We are hiring a general professional."

uploaded_file = render_upload_section()

if st.button("Submit Application", type="primary", use_container_width=True):
    if not uploaded_file:
        st.warning("Please upload your resume to apply.")
    else:
        with st.spinner("Processing application..."):
            text = extract_text(uploaded_file)
            if not text:
                st.error("Failed to read the document. Please ensure it is a valid text-based PDF or DOCX.")
            else:
                features = extract_features(text)
                match = match_job(features, st.session_state.job_description)
                
                record = {
                    "Name": features.get("name"),
                    "Email": features.get("email"),
                    "Match Score": match.get("score"),
                    "Experience (Yrs)": features.get("years_of_experience"),
                    "Top Skills": ", ".join(features.get("skills", [])[:5]),
                    "AI Notes": match.get("reasoning")
                }
                
                add_to_shortlist(record)
                
                st.success("✅ Application submitted successfully!")
                st.info("The HR team will review your profile shortly.")