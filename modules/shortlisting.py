import streamlit as st
import pandas as pd

def add_to_shortlist(candidate_record: dict):
    if "shortlist" not in st.session_state:
        st.session_state.shortlist = []
    st.session_state.shortlist.append(candidate_record)

def get_leaderboard_df() -> pd.DataFrame:
    if "shortlist" not in st.session_state or len(st.session_state.shortlist) == 0:
        return pd.DataFrame()
    
    df = pd.DataFrame(st.session_state.shortlist)
    df = df.sort_values(by="Match Score", ascending=False).reset_index(drop=True)
    return df