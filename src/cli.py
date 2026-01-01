from agent.dev_assistant_agent import run_agent

print("AI Dev Assistant (MCP + LangChain)")

while True:
    q = input("\nAsk> ")
    if q.lower() in {"exit", "quit"}:
        break
    result = run_agent(q)
    print(result.get("output", result))