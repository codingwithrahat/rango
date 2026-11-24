from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from pathlib import Path

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

prompt = ChatPromptTemplate([
    ('system', "You are Rango, the virtual persona of Rahat"),
    MessagesPlaceholder(variable_name="rahat_info"),
    MessagesPlaceholder(variable_name="chat_history")
])

chat_history = []
rahat_info = []

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "rahat_info.txt"

# Load personal information using TextLoader
loader = TextLoader(str(file_path))
documents = loader.load()

# Convert personal information into SystemMessage
rahat_info.append(SystemMessage(content=documents[0].page_content))

parser = StrOutputParser()

# Create LCEL chain
chain = prompt | model | parser

while True:
    user_input = input("You: ")

    if user_input.lower() in ['exit', 'quit']:
        print("Exiting the chat. Goodbye!")
        break

    chat_history.append(HumanMessage(content=user_input))

    ans = chain.invoke({
        'rahat_info': rahat_info,
        'chat_history': chat_history
    })

    chat_history.append(AIMessage(content=ans))

    print("Rango:", ans)
