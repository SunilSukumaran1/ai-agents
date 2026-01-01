from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.tools import read_repo, search_code, summarize_architecture

server = Server("ai-dev-assistant")

server.tool()(read_repo)
server.tool()(search_code)
server.tool()(summarize_architecture)

def main():
    stdio_server(server)

if __name__ == "__main__":
    main()
