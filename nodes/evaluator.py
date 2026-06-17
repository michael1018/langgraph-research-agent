from state import AgentState

MAX_ITERATIONS = 3


def evaluator(state: AgentState) -> str:
    """Decide whether research is sufficient; return the next node name"""
    total_results = len(state["search_results"])
    needed = len(state["sub_questions"])

    print(f"\n[evaluator] {total_results} results collected, {needed} needed, {state['iterations']} iteration(s) done")

    if total_results >= needed or state["iterations"] >= MAX_ITERATIONS:
        print("  → Sufficient data, proceeding to writer")
        return "writer"
    else:
        print("  → Insufficient data, looping back to researcher")
        return "researcher"
