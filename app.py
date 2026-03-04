import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Live Class Quiz")

# 1. TEACHER PANEL (Password protected or hidden)
with st.sidebar:
    st.header("Teacher Dashboard")
    uploaded_file = st.file_uploader("Upload MCQ Excel", type=["xlsx"])
    duration = st.number_input("Test Duration (minutes)", min_value=1, value=10)
    if st.button("Start/Reset Test"):
        st.session_state.start_time = time.time()
        st.session_state.test_active = True

# 2. STUDENT TEST AREA
if uploaded_file and st.session_state.get('test_active'):
    df = pd.read_excel(uploaded_file)
    user_answers = {}
    
    st.title("Live MCQ Test")
    
    # Simple Countdown
    elapsed = time.time() - st.session_state.start_time
    remaining = max(0, int(duration * 60 - elapsed))
    st.metric("Time Remaining", f"{remaining // 60}:{remaining % 60:02d}")

    if remaining > 0:
        for i, row in df.iterrows():
            user_answers[i] = st.radio(f"Q{i+1}: {row['Question']}", 
                                      [row['Option A'], row['Option B'], row['Option C'], row['Option D']], 
                                      key=f"q{i}")
        
        if st.button("Submit Test"):
            # Calculate Marks
            score = 0
            for i, row in df.iterrows():
                # Logic to map Option Text back to A/B/C/D
                mapping = {row['Option A']: 'A', row['Option B']: 'B', row['Option C']: 'C', row['Option D']: 'D'}
                if mapping[user_answers[i]] == row['Correct Answer']:
                    score += 1
            
            st.success(f"Test Submitted! Your Score: {score} / {len(df)}")
            # (Optional) Save results to a Google Sheet or Database here
    else:
        st.error("Time is up!")