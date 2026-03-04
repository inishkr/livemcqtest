import streamlit as st
import pandas as pd

# ... (rest of your sidebar code)

if uploaded_file:
    # Load the data
    df = pd.read_excel(uploaded_file)
    
    # --- CLEANUP STEP: This prevents KeyErrors ---
    # 1. Remove leading/trailing spaces from column names
    df.columns = df.columns.str.strip()
    
    # 2. Check if the required columns exist
    required_columns = ['Question', 'Option A', 'Option B', 'Option C', 'Option D', 'Correct Answer']
    missing_cols = [col for col in required_columns if col not in df.columns]
    
    if missing_cols:
        st.error(f"Error: Missing columns in Excel: {missing_cols}")
        st.info("Please ensure your Excel headers are: Question, Option A, Option B, Option C, Option D, Correct Answer")
    else:
        # If all columns exist, proceed with the quiz
        st.success("Questions loaded successfully!")
        
        user_answers = {}
        for i, row in df.iterrows():
            st.subheader(f"Question {i+1}")
            # Use a list of options safely
            options = [row['Option A'], row['Option B'], row['Option C'], row['Option D']]
            
            user_answers[i] = st.radio(
                row['Question'], 
                options, 
                key=f"q{i}",
                index=None # Starts with no option selected
            )
        
        if st.button("Submit Test"):
            # Scoring logic...
            score = 0
            for i, row in df.iterrows():
                # Map the text selected back to the Letter (A, B, C, or D)
                mapping = {
                    str(row['Option A']): 'A', 
                    str(row['Option B']): 'B', 
                    str(row['Option C']): 'C', 
                    str(row['Option D']): 'D'
                }
                if mapping.get(str(user_answers[i])) == row['Correct Answer']:
                    score += 1
            
            st.balloons()
            st.metric("Your Total Score", f"{score} / {len(df)}")
