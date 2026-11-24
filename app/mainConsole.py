from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

prompt = ChatPromptTemplate([
    ('system', "You are Rango, the virtual persona of rahat"),
    MessagesPlaceholder(variable_name="rahat_info"),
    MessagesPlaceholder(variable_name="chat_history")
])

chat_history = []
rahat_info = []

# with open("../data/rahat_info.txt", "r") as file:
#     rahat_info.extend(file.readlines())

loader = TextLoader("../data/rahat_info.txt")
documents = loader.load()

parser = StrOutputParser()

rahat_info.append(documents[0].page_content) #message plaeholder expects a list of string or massages.
# MessagesPlaceholder accepts a list of messages or strings.
# Strings are converted into HumanMessage by default.

# rahat_info.append(SystemMessage(content=documents[0].page_content))
# # We can explicitly pass SystemMessage instead of using the default HumanMessage.

while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        print("Exiting the chat. Goodbye!")
        break

    chat_history.append(HumanMessage(content=user_input))

    chain = prompt | model | parser

    ans = chain.invoke({'rahat_info': rahat_info, 'chat_history': chat_history})

    chat_history.append(AIMessage(content=ans))

    print("Rango : ", ans)







