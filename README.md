# AI Dev Assistant (MCP + LangChain)

A development assistant agent that combines Model Context Protocol (MCP) with LangChain to provide intelligent code analysis, search, and refactoring capabilities.

## 🚀 Features

- **Repository Reading**: Analyze and read repository source code
- **Semantic Code Search**: Perform intelligent code searches across your codebase
- **Architecture Summarization**: Get high-level summaries of project architecture
- **Refactoring Suggestions**: Receive AI-powered refactoring recommendations
- **Interactive CLI**: Chat-based interface for natural language queries

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- Virtual environment (recommended)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd ai-agents
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```bash
   cp .env.example .env
   ```
   
   Add your OpenAI API key to `.env`:
   ```
   OPENAI_API_KEY=your-openai-api-key-here
   ```

## 📁 Project Structure

```
ai-agents/
├── src/
│   ├── cli.py                    # Interactive CLI interface
│   ├── agent/
│   │   └── dev_assistant_agent.py # Main agent with LangChain integration
│   ├── indexing/
│   │   └── vector_index.py        # Vector indexing for semantic search
│   └── mcp/
│       ├── server.py              # MCP server implementation
│       └── tools.py               # MCP tools definitions
├── faiss_index/                   # Vector index storage
├── .env.example                   # Environment variables template
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🚀 Usage

### Running the CLI

Start the interactive assistant:

```bash
python src/cli.py
```

### Example Queries

Once the CLI is running, you can ask questions like:

```
Ask> Read the repository at ./my-project

Ask> Search for authentication logic in the codebase

Ask> Summarize the architecture of this project

Ask> Suggest refactoring for this code snippet: [paste code]

Ask> exit
```

## 🔧 Configuration

### Agent Configuration

The agent is configured in `src/agent/dev_assistant_agent.py`:

- **Model**: GPT-4.1-mini (configurable)
- **Temperature**: 0 (deterministic outputs)
- **Tools**: ReadRepo, SearchCode, SummarizeArchitecture, RefactorSuggestions

### MCP Server

The MCP server (`src/mcp/server.py`) provides the backend tools that the agent uses to interact with codebases.

### Vector Indexing

Semantic search capabilities are powered by vector indexing in `src/indexing/vector_index.py`.

## 📦 Generating Requirements

To dynamically generate `requirements.txt` based on your project:

### Using pipreqs (Recommended)
```bash
pip install pipreqs
pipreqs . --force --ignore venv
```

### Using pip freeze
```bash
pip freeze > requirements.txt
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Security Notes

- Never commit your `.env` file or expose your API keys
- Add `.env` to `.gitignore`
- Rotate API keys if accidentally exposed

## 🐛 Troubleshooting

### API Key Error
```
OpenAIError: The api_key client option must be set
```
**Solution**: Ensure your `.env` file exists with a valid `OPENAI_API_KEY`

### Import Errors
```
ImportError: cannot import name 'ChatOpenAI'
```
**Solution**: Update LangChain packages:
```bash
pip install --upgrade langchain langchain-openai
```

### MCP Client Issues
Ensure the MCP server is properly configured and accessible.

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ using LangChain, OpenAI, and Model Context Protocol**

