import streamlit as st
import pandas as pd

st.title("Online MCQ Test")

# 1. DEFINE THE FILE UPLOADER (This is the missing piece!)
uploaded_file = st.file_uploader("Upload your MCQ Excel file", type=['xlsx'])

# 2. Now the variable 'uploaded_file' exists, so we can check it
if uploaded_file:
    # Load the data
    df = pd.read_excel(uploaded_file)
    
    # --- CLEANUP STEP: This prevents KeyErrors ---
    df.columns = df.columns.str.strip()
    
    # Check if the required columns exist
    required_columns = ['Question', 'Option A', 'Option B', 'Option C', 'Option D', 'Correct Answer']
    missing_cols = [col for col in required_columns if col not in df.columns]
    
    if missing_cols:
        st.error(f"Error: Missing columns in Excel: {missing_cols}")
    else:
        st.success("Questions loaded successfully!")
        
        user_answers = {}
        # Use a form to prevent the app from rerunning every time a radio button is clicked
        with st.form("quiz_form"):
            for i, row in df.iterrows():
                st.subheader(f"Question {i+1}")
                options = [row['Option A'], row['Option B'], row['Option C'], row['Option D']]
                
                user_answers[i] = st.radio(
                    row['Question'], 
                    options, 
                    key=f"q{i}",
                    index=None 
                )
            
            submit_button = st.form_submit_button("Submit Test")

        if submit_button:
            score = 0
            for i, row in df.iterrows():
                mapping = {
                    str(row['Option A']): 'A', 
                    str(row['Option B']): 'B', 
                    str(row['Option C']): 'C', 
                    str(row['Option D']): 'D'
                }
                if mapping.get(str(user_answers[i])) == str(row['Correct Answer']).strip():
                    score += 1
            
            st.balloons()
            st.metric("Your Total Score", f"{score} / {len(df)}")
else:
    st.info("Please upload an Excel file to start the test.")
