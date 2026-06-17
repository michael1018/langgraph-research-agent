import os
from pathlib import Path
from dotenv import load_dotenv
from graph import build_graph

load_dotenv(dotenv_path=Path(__file__).parent / ".env")


def main():
    topic = input("Enter research topic: ").strip()
    if not topic:
        print("Topic cannot be empty")
        return

    app = build_graph()

    print(f"\nStarting research: {topic}")
    print("=" * 50)

    result = app.invoke({"topic": topic, "search_results": []})

    print("\n" + "=" * 50)
    print("Final Report:\n")
    print(result["report"])


if __name__ == "__main__":
    main()
