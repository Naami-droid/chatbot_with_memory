import streamlit as st
import requests
st.title("Chatbot")
# streamlit is reactive, whenever we press a button, it reruns the whole python script 
# we need to store the chat so we use st.session_state
# 1. Initialize the storage if it doesn't exist yet
if "messages" not in st.session_state:
    st.session_state.messages = []
for chat in st.session_state.messages:
    with st.chat_message(chat["role"]):
        st.markdown(chat['content'])

# the input box and communication box
if prompt:=st.chat_input("Hi, what do you want to chat on, today?"):
#appending the user input in messages so that it can be displayed
    st.session_state.messages.append({'role':'user', 'content':prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    # now we are requesting the response using fastapi
    #fastapi expects a json object
    payload={"history": st.session_state.messages}
    with st.chat_message("assistant"):
        with st.spinner("Connecting to brain......"):
            try:
                response=requests.post("http://127.0.0.1:8000/chat", json=payload)
                print("done1")
            # check if server respond with code=200(Success)
                if response.status_code==200:
                    print("in if start")
                    ai_response= response.json().get("response")
                    print("in if middle")
                    st.markdown(ai_response)
                    st.session_state.messages.append({'role':'assistant', 'content':ai_response})
                    print("in if last")
                else:
                    st.error(f"{response.status_code}, Could not get a response")
            except Exception as e:
                st.error(f"Connection Failed: Please make ensure that your fastapi server is working!")


