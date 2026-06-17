from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.planner import planner
from nodes.researcher import researcher
from nodes.evaluator import evaluator
from nodes.writer import writer


def build_graph():
    graph = StateGraph(AgentState)

    # 註冊節點
    graph.add_node("planner", planner)
    graph.add_node("researcher", researcher)
    graph.add_node("writer", writer)

    # 固定邊
    graph.set_entry_point("planner")
    graph.add_edge("planner", "researcher")

    # 條件邊：evaluator 決定去 researcher 還是 writer
    graph.add_conditional_edges(
        "researcher",
        evaluator,
        {
            "researcher": "researcher",
            "writer": "writer",
        },
    )

    graph.add_edge("writer", END)

    return graph.compile()
