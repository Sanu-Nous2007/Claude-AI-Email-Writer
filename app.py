import streamlit as st
import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)


st.title("AI Email Writer using Claude")

user_input = st.text_area(
    "Enter email points:"
)


if st.button("Generate Email"):

    if user_input:

        response = client.messages.create(
            model="claude-3-5-sonnet-20240620",
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": 
                    f"""
                    Write a professional email based on these points:

                    {user_input}
                    """
                }
            ]
        )


        email = response.content[0].text

        st.subheader("Generated Email")
        st.write(email)
