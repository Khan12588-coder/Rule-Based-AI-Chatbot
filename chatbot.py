"""
Project 1: Rule-Based AI Chatbot (Streamlit UI)
Batch: 2026 | DecodeLabs Industrial Training
Developer: Hassan
Description: Professional web chatbot using strict if-else control flow.
             No ML models used. Pure programmatic decision-making.
"""

import streamlit as st

# 🔹 Page Configuration
st.set_page_config(
    page_title="DecodeLabs AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# 🔹 Header Section
st.title("🤖 Rule-Based AI Chatbot")
st.caption("Project 1 | DecodeLabs Industrial Training 2026 | Control Flow & Logic")
st.markdown("---")

# 🔹 Initialize Session State (Continuous Chat Memory)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "🤖 DecodeBot: Online! Type `help` for commands or `exit` to quit."}
    ]
    st.session_state.running = True

# 🔹 Core Rule-Based Logic Engine
def get_bot_response(user_input: str) -> tuple:
    """Pure if-elif-else decision tree. No external libraries."""
    text = user_input.strip().lower()

    # 1️⃣ Exit Commands
    if text in ["bye", "exit", "quit", "stop"]:
        return "🤖 DecodeBot: Goodbye! Have a productive day ahead! 👋", True

    # 2️⃣ Greetings
    elif text in ["hi", "hello", "hey", "greetings", "good morning", "good evening"]:
        return "🤖 DecodeBot: Hello! I'm your rule-based AI assistant. How can I help you?", False

    # 3️⃣ Help Menu
    elif text == "help":
        return ("🤖 DecodeBot: Supported commands:\n"
                "• Greetings: `hi`, `hello`, `hey`\n"
                "• Status: `how are you`, `what's up`\n"
                "• Knowledge: `what is ai`, `define ai`\n"
                "• System: `help`, `exit`, `bye`"), False

    # 4️⃣ Conversational Logic
    elif text in ["how are you", "what's up", "how do you do"]:
        return "🤖 DecodeBot: I'm running at 100% efficiency! Thanks for asking. 😊", False

    # 5️⃣ Knowledge/Definition
    elif text in ["what is ai", "define ai", "ai meaning", "artificial intelligence"]:
        return ("🤖 DecodeBot: Artificial Intelligence is the simulation of human intelligence "
                "processes by machines, especially computer systems (learning, reasoning, self-correction)."), False

    # 6️⃣ Fallback (Default Response)
    else:
        return ("🤖 DecodeBot: I didn't understand that. "
                "Try `help` to see supported commands, or type `exit` to quit."), False

# 🔹 Display Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 🔹 Chat Input Handler
if prompt := st.chat_input("Type your message here..."):
    if st.session_state.running:
        # 🟢 User Message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 🔵 Bot Response
        response, should_exit = get_bot_response(prompt)
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

        # 🛑 Exit Logic
        if should_exit:
            st.session_state.running = False
            st.warning("🔴 Chat session ended. Refresh page to restart.")
    else:
        st.info("✅ Session already closed. Please refresh to start a new conversation.")