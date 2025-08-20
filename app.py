import streamlit as st
import time
from test_inferance import chatbot

with st.sidebar:
    huggingface_api_key = st.text_input("HuggingFace API Key", key="chatbot_api_key", type="password")
    "[Get an Huggingface API key](https://huggingface.co/settings/tokens/new?tokenType=read)"
    model_name = st.selectbox(
        "Choose a model",
        [
            "mistralai/Mistral-7B-Instruct-v0.3",
            "mistralai/Mistral-7B-Instruct-v0.2",
            "google/flan-t5-large", 
            "tiiuae/falcon-7b-instruct"
        ],
        index=0  # default selected
    )


st.title("chat bot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Let's start chatting! 👇"}]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        if huggingface_api_key :
            try :
                assistant_response = chatbot(prompt, huggingface_api_key)
            except Exception as e:
                st.error(f"Error: {e}")
                assistant_response = "An error occurred. Please try again."
        else:
            assistant_response = "Please enter your Hugging Face API key to continue."

        # Simulate stream of response with milliseconds delay
        for chunk in assistant_response.split():
            full_response += chunk + " "    
            time.sleep(0.05)
            # Add a blinking cursor to simulate typing
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})