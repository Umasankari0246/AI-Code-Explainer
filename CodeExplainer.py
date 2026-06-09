import google.generativeai as genai
import streamlit as st
genai.configure(api_key="API key")
model=genai.GenerativeModel("gemini-2.5-flash")
prompt=st.text_input("AI CODE EXPLAINER 🧑‍💻👩‍💻")
uh =("You are a AI Code Explainer.You should explain the code in simple terms. It should be easy for beginers to understand.  ")
if st.button("submit"):
    response = model.generate_content(prompt+uh)
    st.write(response.text)




# py -m pip install streamlit
#py -m pip install google generativeai
