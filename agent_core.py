# agent_core.py

from openai import OpenAI
from tools.google_tools import google_search
from tools.file_tools import list_files, read_text_file
from tools.openclaw_tools import openclaw_run


def get_client(engine: str = "ollama") -> OpenAI:
    """
    Return an OpenAI-compatible client for either Ollama or LM Studio.
    """
    if engine == "ollama":
        return OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    elif engine == "lm":
        return OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
    else:
        raise ValueError(f"Unknown engine: {engine}")


def chat_once(client: OpenAI, model: str, user_message: str) -> str:
    """
    Send a single message to the model and return the text response.
    """
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": user_message}],
    )
    return resp.choices[0].message.content


def handle_tool_command(command: str) -> str:
    """
    Tool router.
    Commands:

      /ls [path]        -> list files
      /cat <path>       -> read text file
      /google <query>   -> Google Search
      /claw <query>     -> OpenClaw tool call
    """
    parts = command.strip().split(maxsplit=1)
    cmd = parts[0]
    arg = parts[1] if len(parts) > 1 else "."

    if cmd == "/ls":
        return list_files(arg)

    if cmd == "/cat":
        return read_text_file(arg)

    if cmd == "/google":
        return google_search(arg)

    if cmd == "/claw":
        return openclaw_run(arg)

    return f"[tools] Unknown command: {cmd}"


def run_agent(
    engine: str = "ollama",
    model: str = "ollama/llama3.1:8b",
) -> None:
    """
    Interactive loop with simple tools:
      - /ls [path]
      - /cat <path>
      - /google <query>
      - /claw <query>
    Everything else goes to the LLM.
    """
    client = get_client(engine)

    print("==============================================")
    print(f" Local Agent running on: {engine} ({model})")
    print(" Type 'exit' or 'quit' to stop.")
    print(" Tools:")
    print("   /ls [path]        -> list files")
    print("   /cat <path>       -> read text file")
    print("   /google <query>   -> Google Search")
    print("   /claw <query>     -> OpenClaw tool call")
    print("==============================================")

    while True:
        try:
            user_input = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if user_input.strip().lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        # Tool commands
        if user_input.strip().startswith("/"):
            tool_result = handle_tool_command(user_input)
            print(f"\n[Tool]:\n{tool_result}")
            continue

        # Normal LLM chat
        try:
            reply = chat_once(client, model, user_input)
            print(f"\nAgent: {reply}")
        except Exception as e:
            print(f"\n[ERROR] {e}")


if __name__ == "__main__":
    run_agent(engine="lm", model="google/gemma-4-e4b")
