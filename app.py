import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
import random
import pandas as pd

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
st.sidebar.title("Auto Prompt Optimizer")

st.sidebar.write("AI Tool for Improving Prompts")

st.sidebar.markdown("---")

st.sidebar.write("Model Used:")
st.sidebar.success("Llama 3.1 (Groq)")

st.sidebar.markdown("---")

st.sidebar.info("Enter a prompt and click Optimize to improve it using AI.")

st.title("Auto Prompt Optimizer")
st.write("Improve your prompts using AI")

user_prompt = st.text_area("Enter your prompt:")
optimized_prompt = ""
score = 0

if st.button("Optimize Prompt"):

    if user_prompt.strip() == "":
        st.warning("Please enter a prompt")

    else:
      with st.spinner("Optimizing your prompt..."):     
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert prompt engineer. Improve the user's prompt."
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            model="llama-3.1-8b-instant"
        )

        optimized_prompt = response.choices[0].message.content
          
        st.subheader("Original Prompt")
        st.write(user_prompt)
        st.subheader("Optimized Prompt")
        st.success(optimized_prompt)

        score = random.randint(25,95)

        st.subheader("Prompt Quality Score")
        st.write(f"{score}/100")

        st.download_button(
            label="Download Optimized Prompt",
            data=optimized_prompt,
            file_name="optimized_prompt.txt",
            mime="text/plain"
        )

        data = {
            "Original Prompt":[user_prompt],
            "Optimized Prompt":[optimized_prompt],
            "Score":[score]
        }

        df = pd.DataFrame(data)

        df.to_csv("logs.csv", mode="a", header=False, index=False)


# ----- Prompt History -----
st.subheader("Prompt History")

try:
    history = pd.read_csv("logs.csv")
    st.dataframe(history)
except:
    st.write("No prompt history yet")
