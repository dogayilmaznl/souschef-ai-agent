from langgraph.graph import StateGraph, START, END

from src.state_pydantic import AgentState
from src.nodes import recipe_drafter, recipe_critic, recipe_repairer


graph = StateGraph(AgentState)

graph.add_node("recipe_drafter", recipe_drafter)
graph.add_node("recipe_critic", recipe_critic)
graph.add_node("recipe_repairer", recipe_repairer)

graph.add_edge(START, "recipe_drafter")
graph.add_edge("recipe_drafter", "recipe_critic")
graph.add_edge("recipe_critic", "recipe_repairer")
graph.add_edge("recipe_repairer", END)

app = graph.compile()

if __name__ == "__main__":
    recipe_text = input("Paste recipe text: ")
    result = app.invoke({"recipe_text": recipe_text})

    print("\n--- DRAFT JSON ---")
    print(result["draft"].model_dump_json(indent=2))

    print("\n--- CRITIQUE ---")
    print(result["critique"].model_dump_json(indent=2))

    print("\n--- FINAL JSON ---")
    print(result["final_recipe"].model_dump_json(indent=2))
