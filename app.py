import streamlit as st
import ollama

# Page configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🤖",
    layout="wide"
)

# Connect to local AI model
client = ollama.Client(
    host="http://localhost:11434"
)

MODEL = "llama3.2:1b"

# Initialize chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:

    st.title("🤖 Study Assistant")

    if st.button(
        "➕ New Chat",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.header("Study Settings")

    mode = st.selectbox(
        "Select Mode",
        [
            "General Assistant",
            "Explain Concept",
            "Generate Notes",
            "2 Marks Answer",
            "5 Marks Answer",
            "10 Marks Answer",
            "Generate MCQs",
            "Code Assistant",
            "Summarize Text",
            "Interview Preparation"
        ]
    )

    subject = st.selectbox(
        "Select Subject",
        [
            "General",
            "Electronics",
            "Computer Science",
            "Mathematics",
            "Java",
            "Python",
            "Artificial Intelligence",
            "Digital Signal Processing",
            "Digital Image Processing"
        ]
    )

    language = st.selectbox(
        "Language",
        ["English", "Telugu", "Hindi"]
    )

    level = st.selectbox(
        "Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )

    st.divider()

    st.success("Local AI Model")

    st.caption("Model: Llama 3.2 1B")
    st.caption("No API Key Required")
    st.caption("No Premium Subscription")

    # Download conversation
    if st.session_state.messages:

        history = "\n\n".join(
            f"{msg['role'].upper()}:\n{msg['content']}"
            for msg in st.session_state.messages
        )

        st.download_button(
            "⬇ Download Chat",
            data=history,
            file_name="chat_history.txt",
            mime="text/plain",
            use_container_width=True
        )

# Main heading
st.title("🤖 AI Study Assistant")

st.caption(
    "Your personal offline AI learning companion"
)

# Prompt engineering templates
templates = {
    "General Assistant":
        "Answer the user's questions clearly.",

    "Explain Concept":
        "Explain concepts step by step with examples.",

    "Generate Notes":
        "Generate structured academic notes.",

    "2 Marks Answer":
        "Provide a short 2-mark exam answer.",

    "5 Marks Answer":
        "Provide a detailed 5-mark exam answer.",

    "10 Marks Answer":
        "Provide a comprehensive 10-mark exam answer.",

    "Generate MCQs":
        "Generate 5 MCQs with options and answers.",

    "Code Assistant":
        "Explain, generate and debug programming code.",

    "Summarize Text":
        "Summarize the given text into key points.",

    "Interview Preparation":
        "Provide interview questions and explanations."
}

# System prompt
system_prompt = f"""
You are an intelligent AI Study Assistant.

Act as a friendly and experienced teacher.

Subject: {subject}
Language: {language}
Difficulty: {level}

Current task:
{templates[mode]}

Instructions:
- Use simple and understandable language.
- Remember the recent conversation.
- Answer follow-up questions using context.
- Include examples when necessary.
- Check mathematical formulas and calculations.
- Use headings and Markdown formatting.
- Admit uncertainty when you do not know.
- Avoid unnecessary introductions.
"""

# Welcome message
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = ollama.chat(
                    model="llama3.2:1b",
                    messages=st.session_state.messages
                )

                answer = response["message"]["content"]

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(str(e))