from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
from state import AgentState

def researcher(state: AgentState) -> AgentState:
    """Generate a research summary for each sub-question"""
    llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
    results = []

    print(f"\n[researcher] Search round {state['iterations'] + 1}...")

    for question in state["sub_questions"]:
        prompt = f"""Provide a concise research summary (100-150 words) for the following question:

Question: {question}

Provide only the summary content directly, no preamble."""

        response = llm.invoke([HumanMessage(content=prompt)])
        result = f"[{question}]\n{response.content.strip()}"
        results.append(result)
        print(f"  ✓ {question[:40]}...")

    return {
        "search_results": results,
        "iterations": state["iterations"] + 1,
    }
