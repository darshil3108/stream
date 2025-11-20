import streamlit as st
from openai import OpenAI

# Set up OpenAI client
client = OpenAI(api_key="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")

# Streamlit UI
st.title("Chat darshil with GPT-4o-mini")

user_text = st.text_input("Enter your message")

if user_text:
    with st.spinner("Generating response..."):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": user_text}
            ]
        )
        st.markdown("### Response")
        st.write(response.choices[0].message.content)