import pytest
import sys
from pathlib import Path
from fastapi.testclient import TestClient
from fastapi import status

# Add the parent directory to the Python path
sys.path.append(str(Path(__file__).parent.parent))
from mcp_server import app

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint returns available agents"""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "agents" in data
    assert "research_agent" in data["agents"]
    assert "coding_agent" in data["agents"]

def test_chat_endpoint_invalid_agent():
    """Test chat endpoint with invalid agent ID"""
    response = client.post(
        "/chat",
        json={
            "agent_id": "nonexistent_agent",
            "messages": [{"role": "user", "content": "Hello"}]
        }
    )
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert "Agent not found" in response.json()["detail"]

# Note: Testing the actual chat functionality would require mocking the OpenAI API
