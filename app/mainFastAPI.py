from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_core.output_parsers import StrOutputParser


# 1. Load environment variables (.env)
load_dotenv()

# 2. Initialize FastAPI app
app = FastAPI(title="Rango AI Assistant")

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
LOGO_DIR = BASE_DIR / "app logo"
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")
app.mount("/logo", StaticFiles(directory=str(LOGO_DIR)), name="logo")

# 3. Setup Gemini LLM and Prompt
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt = ChatPromptTemplate([
    ("system", "You are Rango, the virtual persona of Rahat here is the information that you need {rahat_info}"),
    MessagesPlaceholder(variable_name="rahat_info"),
    MessagesPlaceholder(variable_name="chat_history")
])

parser = StrOutputParser()
chain = prompt | model | parser

# 4. Load Rahat's personal info from data/rahat_info.txt and CV PDF
txt_path = BASE_DIR / "data" / "rahat_info.txt"
pdf_path = BASE_DIR / "data" / "Mohammad_Rahat_Hossan_CV.pdf"

txt_docs = TextLoader(str(txt_path)).load()
pdf_docs = PyPDFLoader(str(pdf_path)).load()

rahat_info = [
    SystemMessage(content=doc.page_content)
    for doc in (txt_docs + pdf_docs)
]
chat_history = []


# 5. Request & Response models
class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


# 6. API Routes
@app.get("/")
def home():
    return FileResponse(str(FRONTEND_DIR / "index.html"))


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
