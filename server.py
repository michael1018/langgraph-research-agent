import json
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

from graph import build_graph  # noqa: E402 — must load after dotenv

BASE_DIR = Path(__file__).parent

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class ResearchRequest(BaseModel):
    topic: str


@app.get("/")
def index():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.post("/research")
def research(req: ResearchRequest):
    def event_stream():
        graph = build_graph()

        node_labels = {
            "planner": "Breaking down the topic",
            "researcher": "Researching",
            "writer": "Writing report",
        }

        for event in graph.stream(
            {"topic": req.topic, "search_results": []},
            stream_mode="updates",
        ):
            for node_name, state_update in event.items():
                label = node_labels.get(node_name, node_name)

                if node_name == "planner":
                    questions = state_update.get("sub_questions", [])
                    payload = {
                        "type": "progress",
                        "node": node_name,
                        "label": label,
                        "detail": "\n".join(f"• {q}" for q in questions),
                    }

                elif node_name == "researcher":
                    count = len(state_update.get("search_results", []))
                    iteration = state_update.get("iterations", 1)
                    payload = {
                        "type": "progress",
                        "node": node_name,
                        "label": f"{label} (round {iteration})",
                        "detail": f"Collected {count} new result(s)",
                    }

                elif node_name == "writer":
                    payload = {
                        "type": "report",
                        "node": node_name,
                        "label": label,
                        "report": state_update.get("report", ""),
                    }

                else:
                    continue

                yield f"data: {json.dumps(payload, ensure_ascii=False)}\n\n"

        yield f"data: {json.dumps({'type': 'done'})}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
