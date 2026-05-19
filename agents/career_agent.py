from typing import TypedDict
from langgraph.graph import StateGraph, END

from services.gemini_service import generate_ai_response

from memory.faiss_memory import store_memory, retrieve_memory

# Define shared state
class CareerState(TypedDict):
    user_input: str
    skill_analysis: str
    roadmap: str


# NODE 1 — Analyze skills
def analyze_skills(state: CareerState):

    previous_memory = retrieve_memory(state["user_input"])

    prompt = f"""
    Previous memory:
    {previous_memory}

    Analyze this student's skills and weaknesses:

    {state['user_input']}

    Give:
    - strengths
    - weaknesses
    - improvement areas
    """

    analysis = generate_ai_response(prompt)

    # Store new memory
    store_memory(state["user_input"])

    return {
        "skill_analysis": analysis
    }


# NODE 2 — Generate roadmap
def generate_roadmap(state: CareerState):

    prompt = f"""
Based on this analysis:

{state['skill_analysis']}

Return response STRICTLY in this format:

## Strengths
- ...

## Weaknesses
- ...

## 2-Week Roadmap
- Week 1:
- Week 2:

## Practice Problems
- ...

## Final Advice
- ...

Keep it clean, structured, and concise.
"""


# Build workflow graph
graph = StateGraph(CareerState)

# Add nodes
graph.add_node("analyze_skills", analyze_skills)
graph.add_node("generate_roadmap", generate_roadmap)

# Define flow
graph.set_entry_point("analyze_skills")

graph.add_edge("analyze_skills", "generate_roadmap")

graph.add_edge("generate_roadmap", END)

# Compile graph
career_graph = graph.compile()