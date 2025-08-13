import pytest
import sys
import os
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the parent directory to the Python path
sys.path.append(str(Path(__file__).parent.parent))
from mcp_client import MCPClient, Message

def test_client_initialization():
    """Test MCPClient initialization with default and custom URLs"""
    # Test default URL
    client1 = MCPClient()
    assert client1.base_url == "http://localhost:8000"
    
    # Test custom URL
    custom_url = "http://test-server:8000"
    client2 = MCPClient(base_url=custom_url)
    assert client2.base_url == custom_url

@patch('requests.get')
def test_list_agents(mock_get):
    """Test listing available agents"""
    # Setup mock response
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "agents": {
            "test_agent": {"name": "Test Agent", "description": "Test"}
        }
    }
    mock_get.return_value = mock_response
    
    # Test the method
    client = MCPClient()
    result = client.list_agents()
    
    # Verify results
    assert "agents" in result
    assert "test_agent" in result["agents"]
    mock_get.assert_called_once_with("http://localhost:8000/")

@patch('requests.post')
def test_chat(mock_post):
    """Test sending a chat message"""
    # Setup mock response
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": "Test response"}
    mock_post.return_value = mock_response
    
    # Test data
    test_messages = [Message(role="user", content="Hello")]
    
    # Test the method
    client = MCPClient()
    result = client.chat("test_agent", test_messages)
    
    # Verify results
    assert "response" in result
    assert result["response"] == "Test response"
    mock_post.assert_called_once()
