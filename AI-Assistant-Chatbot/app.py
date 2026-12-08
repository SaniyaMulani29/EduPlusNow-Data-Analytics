import streamlit as st
import os
from google import genai 

st.set_page_config(page_title="AI Assistant Chatbot", page_icon=":robot_face:")
st.title("AI Assistant Chatbot")
st.markdown("""
<div class="welcome-card">
    <h3>✨ Your Personal AI Assistant</h3>
    <p>Ask anything. Explore ideas. Get clear answers.</p>
</div>
""", unsafe_allow_html=True)

@st.cache_resource
def get_client():
    return genai.Client()

#------------Design------------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at top left, #482477 0%, transparent 45%),
        linear-gradient(135deg, #160d27, #24143d 55%, #180e2b);
    color: #f8f5ff;
}

/* Center content */
.block-container {
    max-width: 900px;
    padding-top: 2.5rem;
    padding-bottom: 7rem;
}

/* Stylish title */
h1 {
    text-align: center;
    font-size: 2.6rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
    padding: 12px 0;
    margin-bottom: 4px;
    text-shadow: 0 0 25px #c084fc55;
}

/* Welcome message */
.welcome-card {
    text-align: center;
    background: linear-gradient(135deg, #382052, #2a1941);
    border: 1px solid #7650a5;
    border-radius: 20px;
    padding: 25px 20px;
    margin: 12px 0 28px 0;
    box-shadow: 0 10px 35px #09051255;
}

.welcome-card h3 {
    color: #e9d5ff;
    font-size: 1.3rem;
    margin: 0 0 8px 0;
}

.welcome-card p {
    color: #d8cbea;
    margin: 0;
    font-size: 0.98rem;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: rgba(65, 43, 91, 0.72);
    border: 1px solid #594071;
    border-radius: 18px;
    padding: 16px;
    margin: 12px 0;
    box-shadow: 0 5px 18px #09051222;
}

/* Chat text */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #f5f0ff;
    line-height: 1.7;
}

/* Chat input */
[data-testid="stChatInput"] {
    background-color: #ffffff;
    border: 2px solid #a855f7;
    border-radius: 18px;
    box-shadow: 0 0 22px #a855f733;
    overflow: hidden;
}

/* Input typing area */
[data-testid="stChatInput"] textarea {
    background-color: #ffffff;
    color: #24143d;
    font-weight: 600;
    caret-color: #7c3aed;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #777777;
    opacity: 1;
}

/* Input focus */
[data-testid="stChatInput"]:focus-within {
    border-color: #d8b4fe;
    box-shadow: 0 0 25px #a855f755;
}

/* Send button */
[data-testid="stChatInput"] button {
    color: #7c3aed;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-thumb {
    background: #7650a5;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


#------------show previous  questions-----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

#----------input-----------
question = st.chat_input("Ask your question:")

if question:
    st.session_state.messages.append({
        "role": "user", 
        "content": question})
    with st.chat_message("user"):
        st.markdown(question)

#----------AI response-----------
    
    with st.chat_message("assistant"):
        st.write("AI is thinking...")
        try:
            response = get_client().models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=(
                "You are a helpful AI Assistant Chatbot. "
                "Answer the user's question clearly and politely.\n\n"
                f"User question: {question}"
                )
            )

            if response.text:
                answer = response.text
                st.markdown(answer)

                st.session_state.messages.append({
                "role": "assistant",
                "content": answer
                })
            else:
                st.warning("I could not generate an answer. Please try again.")

        except Exception as e:
            st.error(f"Error details: {e}")