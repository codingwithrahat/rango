
# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv

# from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_core.messages import HumanMessage, AIMessage

# import streamlit as st

# load_dotenv()

# st.title("Rango - Virtual Persona of Rahat")

# # User input
# question = st.text_input(
#     "Your Question",
#     placeholder="e.g. Tell me about Rahat's education background?"
# )

# # AI model
# model = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )

# # Read Rahat's information once
# from pathlib import Path

# INFO_FILE = Path(__file__).resolve().parent.parent / "data" / "rahat_info.txt"

# with open(INFO_FILE, "r", encoding="utf-8") as file:
#     rahat_info = file.read()

# # Chat prompt
# chat_template = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         """You are Rango, the virtual persona of Rahat.

# Here is information about Rahat:
# {rahat_info}

# Answer questions about Rahat using this information.
# Do not invent personal details.
# """
#     ),
#     MessagesPlaceholder(variable_name="chat_history"),
#     ("human", "{query}")
# ])

# # Initialize chat history
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # Ask button
# if st.button("Ask Rango") and question.strip():

#     prompt = chat_template.invoke({
#         "rahat_info": rahat_info,
#         "chat_history": st.session_state.chat_history,
#         "query": question
#     })

#     with st.spinner("Rango is thinking..."):
#         ans = model.invoke(prompt)

#     response = ans.content[0]['text']

#     # Display answer
#     st.write("**Rango:**")
#     st.write(response)

#     # Save conversation
#     st.session_state.chat_history.append(
#         HumanMessage(content=question)
#     )

#     st.session_state.chat_history.append(
#         AIMessage(content=str(response))
#     )

# # Display previous conversation
# st.subheader("Chat History")

# for message in st.session_state.chat_history:
#     if isinstance(message, HumanMessage):
#         st.write("**You:**", message.content)
#     elif isinstance(message, AIMessage):
#         st.write("**Rango:**", message.content)



#porfessional ui 

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

import streamlit as st
from pathlib import Path

load_dotenv()

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Rango — Rahat's Virtual Persona",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background-color: #f8fafc;
    }

    /* Remove default top padding */
    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e5e7eb;
    }

    /* Header */
    .rango-header {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 18px;
        padding: 22px 26px;
        margin-bottom: 24px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .rango-title {
        font-size: 30px;
        font-weight: 700;
        color: #111827;
        margin: 0;
    }

    .rango-subtitle {
        color: #6b7280;
        font-size: 15px;
        margin-top: 5px;
    }

    /* Chat bubbles */
    .user-message {
        background: #111827;
        color: white;
        padding: 13px 17px;
        border-radius: 16px 16px 4px 16px;
        margin: 10px 0 10px auto;
        max-width: 75%;
        width: fit-content;
        line-height: 1.55;
    }

    .ai-message {
        background: white;
        color: #1f2937;
        padding: 14px 18px;
        border-radius: 16px 16px 16px 4px;
        margin: 10px 0;
        max-width: 80%;
        border: 1px solid #e5e7eb;
        line-height: 1.6;
        box-shadow: 0 2px 5px rgba(15, 23, 42, 0.03);
    }

    .message-label {
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 5px;
        opacity: 0.65;
    }

    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 80px 20px;
        color: #6b7280;
    }

    .empty-icon {
        font-size: 48px;
        margin-bottom: 12px;
    }

    .empty-title {
        font-size: 22px;
        font-weight: 600;
        color: #374151;
    }

    /* Sidebar profile */
    .profile-card {
        background: #f8fafc;
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 18px;
        margin: 15px 0;
    }

    .profile-name {
        font-size: 18px;
        font-weight: 700;
        color: #111827;
    }

    .profile-role {
        font-size: 13px;
        color: #6b7280;
        margin-top: 3px;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 10px;
        border: 1px solid #d1d5db;
        font-weight: 600;
    }

    /* Input */
    div[data-testid="stTextInput"] input {
        border-radius: 12px;
        border: 1px solid #d1d5db;
        padding: 13px;
    }

</style>
""", unsafe_allow_html=True)


# -----------------------------
# Load Rahat Information
# -----------------------------

INFO_FILE = Path(__file__).resolve().parent.parent / "data" / "rahat_info.txt"

with open(INFO_FILE, "r", encoding="utf-8") as file:
    rahat_info = file.read()


# -----------------------------
# AI Model
# -----------------------------

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)


# -----------------------------
# Prompt
# -----------------------------

chat_template = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are Rango, the virtual persona of Rahat.

Here is information about Rahat:

{rahat_info}

Answer questions about Rahat using ONLY this information.

Rules:
- Do not invent personal details.
- If the information is unavailable, clearly say you don't know.
- Be friendly, concise and professional.
- Speak naturally as Rango.
"""
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])


# -----------------------------
# Session State
# -----------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.markdown("## 🤖 Rango")

    st.markdown("""
    <div class="profile-card">
        <div class="profile-name">Rahat Hossan</div>
        <div class="profile-role">CSE Student · Software Engineer</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### About Rango")

    st.write(
        "Rango is an AI-powered virtual persona "
        "that answers questions about Rahat's "
        "education, projects, skills and experience."
    )

    st.divider()

    st.markdown("### 💡 Try asking")

    st.caption("• What does Rahat study?")
    st.caption("• Tell me about Rahat's projects.")
    st.caption("• What programming languages does Rahat know?")
    st.caption("• What are Rahat's career goals?")

    st.divider()

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.caption("Rango v1.0")


# -----------------------------
# Main Header
# -----------------------------

st.markdown("""
<div class="rango-header">

    <div class="rango-title">
        🤖 Rango
    </div>

    <div class="rango-subtitle">
        Rahat's Virtual Persona · Ask anything about Rahat
    </div>

</div>
""", unsafe_allow_html=True)


# -----------------------------
# Chat Area
# -----------------------------

if len(st.session_state.chat_history) == 0:

    st.markdown("""
    <div class="empty-state">

        <div class="empty-icon">👋</div>

        <div class="empty-title">
            Welcome to Rango
        </div>

        <p>
            I'm Rango, Rahat's virtual persona.<br>
            Ask me something about his education,
            projects, skills or career.
        </p>

    </div>
    """, unsafe_allow_html=True)


else:

    for message in st.session_state.chat_history:

        if isinstance(message, HumanMessage):

            st.markdown(
                f"""
                <div class="user-message">
                    <div class="message-label">You</div>
                    {message.content}
                </div>
                """,
                unsafe_allow_html=True
            )

        elif isinstance(message, AIMessage):

            st.markdown(
                f"""
                <div class="ai-message">
                    <div class="message-label">🤖 Rango</div>
                    {message.content}
                </div>
                """,
                unsafe_allow_html=True
            )


# -----------------------------
# Input Area
# -----------------------------

st.divider()

question = st.text_input(
    "Ask Rango",
    placeholder="e.g. Tell me about Rahat's education background...",
    label_visibility="collapsed"
)

col1, col2, col3 = st.columns([3, 1, 3])

with col2:

    ask = st.button(
        "Ask Rango →",
        use_container_width=True
    )


# -----------------------------
# Ask Rango
# -----------------------------

if ask and question.strip():

    prompt = chat_template.invoke({
        "rahat_info": rahat_info,
        "chat_history": st.session_state.chat_history,
        "query": question
    })

    with st.spinner("Rango is thinking..."):

        ans = model.invoke(prompt)

    # Gemini may return different content formats
    if isinstance(ans.content, str):
        response = ans.content

    elif isinstance(ans.content, list):
        response = ""

        for item in ans.content:

            if isinstance(item, dict) and "text" in item:
                response += item["text"]

            else:
                response += str(item)

    else:
        response = str(ans.content)

    # Save conversation
    st.session_state.chat_history.append(
        HumanMessage(content=question)
    )

    st.session_state.chat_history.append(
        AIMessage(content=response)
    )

    st.rerun()