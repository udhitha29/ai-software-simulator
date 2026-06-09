from langgraph.graph import StateGraph, END
from typing import TypedDict

from ai_agents import (
    planner_agent,
    architecture_agent,
    database_agent,
    coder_agent,
    reviewer_agent,
    tester_agent
)

class ProjectState(TypedDict):
    prompt: str
    requirements: str
    architecture: str
    database: str
    code: str
    review: str
    test_cases: str

workflow = StateGraph(ProjectState)

workflow.add_node("planner", planner_agent)
workflow.add_node("architecture", architecture_agent)
workflow.add_node("database", database_agent)
workflow.add_node("coder", coder_agent)
workflow.add_node("reviewer", reviewer_agent)
workflow.add_node("tester", tester_agent)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "architecture")
workflow.add_edge("architecture", "database")
workflow.add_edge("database", "coder")
workflow.add_edge("coder", "reviewer")
workflow.add_edge("reviewer", "tester")
workflow.add_edge("tester", END)

app = workflow.compile()