from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI(title="MCP Server")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Agent Registry
class Agent:
    def __init__(self, name: str, description: str, model: str = "gpt-3.5-turbo"):
        self.name = name
        self.description = description
        self.model = model
        self.messages = []

# Initialize agents
agents = {
    "research_agent": Agent(
        name="Research Agent",
        description="Specialized in web research and summarization"
    ),
    "coding_agent": Agent(
        name="Coding Assistant",
        description="Specialized in code generation and debugging"
    )
}

# Models
class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    agent_id: str
    messages: List[Message]
    temperature: float = 0.7

# Routes
@app.get("/")
async def root():
    return {
        "message": "MCP Server is running",
        "agents": {agent_id: {"name": agent.name, "description": agent.description} 
                  for agent_id, agent in agents.items()}
    }

@app.post("/chat")
async def chat(chat_request: ChatRequest):
    agent = agents.get(chat_request.agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    try:
        try:
            response = client.chat.completions.create(
                model=agent.model,
                messages=[m.model_dump() for m in chat_request.messages],
                temperature=chat_request.temperature
            )
            return {
                "response": response.choices[0].message.content,
                "agent_id": chat_request.agent_id,
                "model": agent.model
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"OpenAI API error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
