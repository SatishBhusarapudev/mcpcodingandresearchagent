import requests
from pydantic import BaseModel
from typing import List, Optional
import json

class Message(BaseModel):
    role: str
    content: str

class MCPClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        
    def list_agents(self) -> dict:
        """List all available agents"""
        response = requests.get(f"{self.base_url}/")
        return response.json()
    
    def chat(self, agent_id: str, messages: List[Message], temperature: float = 0.7) -> dict:
        """Send a chat message to the specified agent"""
        try:
            response = requests.post(
                f"{self.base_url}/chat",
                json={
                    "agent_id": agent_id,
                    "messages": [m.model_dump() for m in messages],
                    "temperature": temperature
                },
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e), "details": response.text if 'response' in locals() else 'No response'}

def main():
    client = MCPClient()
    
    # List available agents
    print("Available Agents:")
    agents = client.list_agents()
    for agent_id, agent_info in agents["agents"].items():
        print(f"- {agent_id}: {agent_info['name']} ({agent_info['description']})")
    
    # Example usage
    agent_id = input("\nEnter agent ID to chat with: ")
    print(f"\nChat with {agents['agents'][agent_id]['name']} (type 'exit' to quit)")
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == 'exit':
            break
            
        messages.append({"role": "user", "content": user_input})
        
        try:
            response = client.chat(
                agent_id=agent_id,
                messages=[Message(**m) for m in messages]
            )
            
            if "error" in response:
                print(f"\nError: {response.get('error')}")
                if "details" in response:
                    print(f"Details: {response['details']}")
            else:
                assistant_message = response.get("response", "No response received")
                print(f"\nAssistant: {assistant_message}")
                messages.append({"role": "assistant", "content": assistant_message})
            
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
