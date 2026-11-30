from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser

# 1. Load environment variables (.env)
load_dotenv()

# 2. Initialize FastAPI app
app = FastAPI(title="Rango AI Assistant")

# 3. Setup Gemini LLM and Prompt
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt = ChatPromptTemplate([
    ("system", "You are Rango, the virtual persona of Rahat"),
    MessagesPlaceholder(variable_name="rahat_info"),
    MessagesPlaceholder(variable_name="chat_history"),
])

parser = StrOutputParser()
chain = prompt | model | parser

# 4. Load Rahat's personal info from data/rahat_info.txt
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "rahat_info.txt"

loader = TextLoader(str(file_path))
documents = loader.load()

rahat_info = [SystemMessage(content=documents[0].page_content)]
chat_history = []


# 5. Request & Response models
class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


# 6. API Routes
@app.get("/")
def home():
    return {"message": "Rango API is running!"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    # Add user message to history
    chat_history.append(HumanMessage(content=request.message))

    # Get reply from Gemini
    ans = chain.invoke({
        "rahat_info": rahat_info,
        "chat_history": chat_history,
    })

    # Add AI reply to history
    chat_history.append(AIMessage(content=ans))

    return ChatResponse(reply=ans)


@app.post("/reset")
def reset_chat():
    chat_history.clear()
    return {"message": "Chat history cleared!"}
