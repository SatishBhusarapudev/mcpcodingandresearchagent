# MCP Agent System

A Multi-Agent System built with FastAPI and OpenAI, featuring specialized agents for different tasks.

## Features

- **Research Agent**: Specialized in web research and summarization
- **Coding Assistant**: Specialized in code generation and debugging
- **RESTful API**: Built with FastAPI for easy integration
- **Test Coverage**: Includes unit tests for both client and server

## Prerequisites

- Python 3.8+
- OpenAI API key

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/mcp-agent-system.git
   cd mcp-agent-system
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Unix or MacOS:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key to `.env`
   ```
   OPENAI_API_KEY=your-api-key-here
   ```

## Usage

1. Start the server:
   ```bash
   python mcp_server.py
   ```

2. In a new terminal, run the client:
   ```bash
   python mcp_client.py
   ```

3. Follow the prompts to select an agent and start chatting!

## Project Structure

```
mcp-agent-system/
├── .gitignore
├── README.md
├── requirements.txt
├── mcp_server.py        # FastAPI server implementation
├── mcp_client.py        # Command-line client
├── .env                 # Environment variables (not versioned)
└── tests/               # Test files
    ├── __init__.py
    ├── test_server.py
    └── test_client.py
```

## Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage report
pytest --cov=. tests/
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Powered by [OpenAI](https://openai.com/)
- Testing with [pytest](https://docs.pytest.org/)

---

*Note: Remember to keep your API keys secure and never commit them to version control.*
