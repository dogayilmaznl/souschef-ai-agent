from .state_pydantic import AgentState, Recipe, RecipeCritique
from .tooling import llm, llmReasoning
from .prompts import draft_prompt, critique_prompt, repair_prompt

# Node1


def recipe_drafter(state: AgentState):
    """Create the first structured JSON draft from raw recipe text."""

    recipe_text = state["recipe_text"]

    structured_llm = llm.with_structured_output(Recipe, method="json_mode")

    prompt = draft_prompt.format(recipe_text=recipe_text)
    draft = structured_llm.invoke(prompt)

    return {"draft": draft}

# Node 2


def recipe_critic(state: AgentState):
    """Critique the draft JSON (structured critique)."""

    draft: Recipe = state["draft"]

    structured_llm = llmReasoning.with_structured_output(RecipeCritique, method="json_mode")

    prompt = critique_prompt.format(candidate_json=draft.model_dump_json(indent=2))

    critique = structured_llm.invoke(prompt)

    return {"critique": critique}

# Node 3


def recipe_repairer(state: AgentState):
    """Improve the JSON using critique, returning final structured recipe."""

    recipe_text = state["recipe_text"]
    draft: Recipe = state["draft"]
    critique: RecipeCritique = state["critique"]

    structured_llm = llm.with_structured_output(Recipe, method="json_mode")

    prompt = repair_prompt.format(
        recipe_text=recipe_text,
        candidate_json=draft.model_dump_json(indent=2),
        strengths=", ".join(critique.strengths),
        weaknesses=", ".join(critique.weaknesses),
        uncertainties=", ".join(critique.uncertainties),
    )

    final_recipe = structured_llm.invoke(prompt)

    return {"final_recipe": final_recipe}
