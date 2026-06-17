from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
from state import AgentState

def writer(state: AgentState) -> AgentState:
    """Combine all research results and produce a Markdown report"""
    llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
    combined = "\n\n".join(state["search_results"])

    prompt = f"""You are a professional report writer.
Using the research data below, write a well-structured Markdown report on the topic: "{state["topic"]}".

The report must include:
- An introduction paragraph
- Key findings for each sub-question (using ## headings)
- A conclusion paragraph

Research data:
{combined}"""

    print("\n[writer] Compiling data and generating report...")
    response = llm.invoke([HumanMessage(content=prompt)])

    return {"report": response.content.strip()}
