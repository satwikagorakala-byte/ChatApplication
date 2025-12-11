import streamlit as st

# Application title
st.title("💬 Simple Chat Application")

# Session state for storing messages
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Input box for user message
user_input = st.text_input("Type your message:")

# When user presses ENTER
if user_input:
    st.session_state["messages"].append(("You", user_input))

# Display chat messages
st.subheader("Chat History")
for sender, msg in st.session_state["messages"]:
    st.write(f"**{sender}:** {msg}")
