from typing import TypedDict, List
from pydantic import BaseModel


class IngredientComponent(BaseModel):
    name: str
    quantity: str | int | None
    unit: str
    notes: str


class Step(BaseModel):
    order: int
    instructions: str
    duration_sec: int


class RecipeVar(BaseModel):
    var_name: str = "Default"
    servings: int
    ingredients: List[IngredientComponent]
    steps: List[Step]


class Recipe(BaseModel):
    rec_name: str
    description: str
    vars: List[RecipeVar]


class RecipeCritique(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    uncertainties: List[str]


class AgentState(TypedDict, total=False):
    recipe_text: str
    draft: Recipe
    critique: RecipeCritique
    final_recipe: Recipe
