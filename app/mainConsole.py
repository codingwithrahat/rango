from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

chat_template = ChatPromptTemplate([
    ('system', "You are Rango, the virtual persona of rahat"),
    MessagesPlaceholder(variable_name="rahat_info"),
    MessagesPlaceholder(variable_name="chat_history")
])

rahat_info = []

chat_history = []

with open("../data/rahat_info.txt", "r") as file:
    rahat_info.extend(file.readlines())


while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        print("Exiting the chat. Goodbye!")
        break

    chat_history.append(HumanMessage(content=user_input))

    prompt = chat_template.invoke({'rahat_info': rahat_info, 'chat_history': chat_history})

    ans = model.invoke(prompt)

    chat_history.append(AIMessage(content=ans.content))

    print(f"Rango: {ans.content[0]['text']}")







