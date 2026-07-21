import streamlit as st
from groq import Groq

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

st.title("AI Chat Assistant")

question = st.text_input("Ask Anything")

if st.button("Ask"):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    st.write(response.choices[0].message.content)
