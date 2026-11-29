import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # Load environment variables from .env file
st.set_page_config(page_title="Chatbot with Groq API", page_icon="🤖", layout="centered"
                   )

st.title("Generative AI Chatbot with Groq API")



chat_history = st.session_state.get("chat_history", [])

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []



# show messages from history on app rerun
for message in st.session_state.chat_history:
    if message["role"] == "user":
        st.markdown(f"**User:** {message['content']}")
    else:
        st.markdown(f"**Bot:** {message['content']}")


llm = ChatGroq(
    model="openai/gpt-oss-20b",  # Specify the model you want to use
    temperature=0.0,  # Adjust the temperature for creativity
)

user_prompt = st.chat_input("You: ", key="user_input")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(
        input= [{"role": "system", "content": "You are a helpful assistant."}, *st.session_state.chat_history]
    )

    assistant_message = response.content
    chat_history.append({"role": "assistant", "content": assistant_message})

    with st.chat_message("assistant"):
        st.markdown(assistant_message)
