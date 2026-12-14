import json
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, FileResponse
from pydantic import BaseModel
from openai import OpenAI

load_dotenv()
client = OpenAI()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[Message]   # כל ההיסטוריה, כולל השאלה החדשה

def sse(data: dict) -> str:
    return f"data: {json.dumps(data, ensure_ascii=False)}\n\n"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def index():
    return FileResponse("index.html")

@app.post("/ask")
def ask(req: ChatRequest):
    def generate():
        stream = client.responses.create(
            model="gpt-6-luna",
            input=[m.model_dump() for m in req.messages],
            stream=True,
        )
        for event in stream:
            if event.type == "response.output_text.delta":
                yield sse({"type": "delta", "text": event.delta})
            elif event.type == "response.completed":
                u = event.response.usage
                yield sse({
                    "type": "usage",
                    "input_tokens": u.input_tokens,
                    "output_tokens": u.output_tokens,
                })
    return StreamingResponse(generate(), media_type="text/event-stream")