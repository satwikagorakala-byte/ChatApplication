import streamlit as st
import pandas as pd
import os

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="Chat App with File Upload", page_icon="💬", layout="centered")

st.title("💬 Chat Application")

# ----------------------------
# SESSION STATE
# ----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ----------------------------
# SHOW CHAT MESSAGES
# ----------------------------
st.subheader("Chat Section")

for sender, message in st.session_state.chat_history:
    if sender == "user":
        st.markdown(f"🧑 **You**: {message}")
    else:
        st.markdown(f"🤖 **Bot**: {message}")


# ----------------------------
# USER INPUT
# ----------------------------
user_msg = st.text_input("Type your message...")

if st.button("Send"):
    if user_msg:
        st.session_state.chat_history.append(("user", user_msg))
        bot_response = f"You said: {user_msg}"
        st.session_state.chat_history.append(("bot", bot_response))
    st.rerun()



# ----------------------------
# FILE UPLOADING
# ----------------------------
st.subheader("📁 Upload a File")

uploaded_file = st.file_uploader("Upload CSV, Excel, or Text file", type=["csv", "xlsx", "txt"])

if uploaded_file is not None:
    st.success("File uploaded successfully!")

    # Display file details
    st.write("### File Details")
    st.write({
        "Filename": uploaded_file.name,
        "File Type": uploaded_file.type,
        "File Size": f"{uploaded_file.size/1024:.2f} KB"
    })

    # ----------------------------
    # HANDLE DIFFERENT FILE TYPES
    # ----------------------------
    st.write("### File Preview")

    file_ext = uploaded_file.name.split(".")[-1]

    if file_ext == "csv":
        df = pd.read_csv(uploaded_file)
        st.dataframe(df)
    elif file_ext == "xlsx":
        df = pd.read_excel(uploaded_file)
        st.dataframe(df)
    elif file_ext == "txt":
        content = uploaded_file.read().decode("utf-8")
        st.text(content)
        df = None
    else:
        df = None
        st.error("Unsupported file type")

    # ----------------------------
    # SUMMARY STATISTICS FOR TABLE FILES
    # ----------------------------
    if df is not None:
        st.write("### 📊 Summary Statistics")
        st.write(df.describe())