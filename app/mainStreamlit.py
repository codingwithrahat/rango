
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

import streamlit as st

load_dotenv()

st.title("Rango - Virtual Persona of Rahat")

# User input
question = st.text_input(
    "Your Question",
    placeholder="e.g. Tell me about Rahat's education background?"
)

# AI model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Read Rahat's information once
from pathlib import Path

INFO_FILE = Path(__file__).resolve().parent.parent / "data" / "rahat_info.txt"

with open(INFO_FILE, "r", encoding="utf-8") as file:
    rahat_info = file.read()

# Chat prompt
chat_template = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are Rango, the virtual persona of Rahat.

Here is information about Rahat:
{rahat_info}

Answer questions about Rahat using this information.
Do not invent personal details.
"""
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Ask button
if st.button("Ask Rango") and question.strip():

    prompt = chat_template.invoke({
        "rahat_info": rahat_info,
        "chat_history": st.session_state.chat_history,
        "query": question
    })

    with st.spinner("Rango is thinking..."):
        ans = model.invoke(prompt)

    response = ans.content[0]['text']

    # Display answer
    st.write("**Rango:**")
    st.write(response)

    # Save conversation
    st.session_state.chat_history.append(
        HumanMessage(content=question)
    )

    st.session_state.chat_history.append(
        AIMessage(content=str(response))
    )

# Display previous conversation
st.subheader("Chat History")

for message in st.session_state.chat_history:
    if isinstance(message, HumanMessage):
        st.write("**You:**", message.content)
    elif isinstance(message, AIMessage):
        st.write("**Rango:**", message.content)
