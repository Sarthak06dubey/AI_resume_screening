import streamlit as st
from modules.shortlisting import get_leaderboard_df

st.set_page_config(page_title="Admin Dashboard", page_icon="🔒", layout="wide")

# ==========================================
# 🔒 AUTHENTICATION SYSTEM
# ==========================================
# Set your secure password here (For production, consider using st.secrets or .env)
ADMIN_PASSWORD = "admin" 

# Initialize authentication state
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Show login screen if not authenticated
if not st.session_state.authenticated:
    st.title("🔒 Admin Login")
    st.write("Please enter the password to access the ATS Dashboard.")
    
    # Use a form so the user can just press "Enter" to submit
    with st.form("login_form"):
        password_input = st.text_input("Password", type="password", placeholder="Enter password...")
        submit_button = st.form_submit_button("Login")
        
        if submit_button:
            if password_input == ADMIN_PASSWORD:
                st.session_state.authenticated = True
                st.rerun() # Instantly refresh the page to show the dashboard
            else:
                st.error("❌ Incorrect Password. Please try again.")
    
    # st.stop() prevents the rest of the code on this page from running
    st.stop() 


# ==========================================
# 🛡️ ADMIN DASHBOARD (Protected Content)
# ==========================================
col1, col2 = st.columns([0.85, 0.15])
with col1:
    st.title("🛡️ ATS Admin Dashboard")
with col2:
    # Add a handy logout button
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.authenticated = False
        st.rerun()

st.markdown("---")

# 1. Active Job Configuration
st.subheader("1. Active Job Configuration")
if "job_description" not in st.session_state:
    st.session_state.job_description = "We are hiring a general professional."

new_jd = st.text_area(
    "Define the requirements the AI should look for:", 
    value=st.session_state.job_description, 
    height=150
)

if st.button("Update Job Description", type="primary"):
    st.session_state.job_description = new_jd
    st.success("✅ System updated. Future resumes will be evaluated against this new description.")

st.markdown("---")

# 2. Candidate Leaderboard
st.subheader("2. Candidate Leaderboard")

df = get_leaderboard_df()

if df.empty:
    st.info("No candidates have applied yet. As resumes are submitted, they will appear here.")
else:
    st.dataframe(df, use_container_width=True)
    
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Leaderboard as CSV",
        data=csv,
        file_name="candidate_shortlist.csv",
        mime="text/csv",
    )