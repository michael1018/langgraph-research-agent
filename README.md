# LangGraph Research Assistant

A multi-step research agent built with LangGraph. Given a topic, it automatically breaks down the question, searches for information, evaluates the results, and produces a structured Markdown report.

## Agent Architecture

```
                        START
                    (User inputs topic)
                          │
                          ▼
                    ┌─────────────┐
                    │   planner   │  Breaks topic into sub-questions
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
              ┌────▶│ researcher  │  Searches each sub-question
              │     └──────┬──────┘
              │            │
              │            ▼
              │     ┌─────────────┐
              │     │  evaluator  │  Is the data sufficient?
              │     └──────┬──────┘
              │            │
              │     ┌──────┴──────┐
              │   no             yes
              └────┘              │
            (max 3x)              ▼
                          ┌─────────────┐
                          │   writer    │  Compiles data into report
                          └──────┬──────┘
                                 │
                                 ▼
                               END
                           (Report output)
```

## LangGraph Core Concepts

| Concept | Description | Role in this project |
|---------|-------------|----------------------|
| `StateGraph` | Container for the entire workflow | Connects all nodes |
| `AgentState` | Shared data across all nodes | topic, sub_questions, search_results, report, iterations |
| `Node` | Each processing step | planner / researcher / evaluator / writer |
| `Edge` | Fixed connection between nodes | planner → researcher → evaluator |
| `Conditional Edge` | Routes based on state | evaluator decides if data is sufficient |
| `Loop` | Loops back when condition not met | researcher retries up to 3 times |

## Node Descriptions

- **planner** — Breaks the topic into 3–5 sub-questions
- **researcher** — Searches each sub-question (tool call)
- **evaluator** — Checks if data is sufficient; routes to researcher or writer
- **writer** — Combines all results and produces a Markdown report

## Installation & Usage

```bash
# Install dependencies
pip install -r requirements.txt

# Copy and fill in your API key
copy .env.example .env

# Run CLI
python main.py

# Run web server
uvicorn server:app --reload
```

Then open `http://localhost:8000` in your browser.

## Project Structure

```
langgraph-research-agent/
├── README.md
├── requirements.txt
├── .env.example
├── main.py           # CLI entry point
├── server.py         # FastAPI web server with SSE streaming
├── graph.py          # StateGraph definition
├── state.py          # AgentState definition
├── static/
│   └── index.html    # Frontend UI
└── nodes/
    ├── planner.py
    ├── researcher.py
    ├── evaluator.py
    └── writer.py
```
