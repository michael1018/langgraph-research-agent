from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
from state import AgentState


def planner(state: AgentState) -> AgentState:
    """Break the topic into 3-5 sub-questions"""
    llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
    prompt = f"""You are a research planner.
Break down the following topic into 3 to 5 specific sub-questions. Write each question on its own line with no numbering or bullet symbols.

Topic: {state["topic"]}"""

    response = llm.invoke([HumanMessage(content=prompt)])
    questions = [q.strip() for q in response.content.strip().split("\n") if q.strip()]

    print(f"\n[planner] Generated {len(questions)} sub-questions:")
    for q in questions:
        print(f"  - {q}")

    return {"sub_questions": questions, "iterations": 0}
