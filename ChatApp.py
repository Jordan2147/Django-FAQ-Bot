import streamlit as st
import openai
import os

# Load your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="AI FAQ Assistant", page_icon="🤖")

st.title("🤖 Django Assistant")
st.write("Ask me anything about Django and I’ll try to help!")

# Store chat history in session
if "history" not in st.session_state:
    st.session_state.history = []

# User input
user_question = st.text_input("Your question:")

if st.button("Get Answer") and user_question:
    with st.spinner("Thinking..."):
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": user_question},
            ]
        )
        answer = response["choices"][0]["message"]["content"]
        
        # Save to history
        st.session_state.history.append((user_question, answer))

# Display chat history
if st.session_state.history:
    st.subheader("Conversation History")
    for i, (q, a) in enumerate(st.session_state.history):
        st.markdown(f"**Q{i+1}:** {q}")
        st.markdown(f"**A{i+1}:** {a}")

# Download transcript
if st.session_state.history:
    transcript = "\n".join([f"Q: {q}\nA: {a}" for q, a in st.session_state.history])
    st.download_button("📥 Download Transcript", transcript, file_name="chat_history.txt")
