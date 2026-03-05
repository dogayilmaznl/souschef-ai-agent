# Souschef AI Recipe Agent

This project implements a simple AI Agent that converts plain unstructured recipe texts into structured JSONs. This agent takes a recipe written in natural language and produces a schema containing ingredients, steps, methods and so on.

## Project Architecture

This agent is built using LangGraph. 
Workflow:
    Recipe Text -> Draft JSON -> Critique -> Repair -> Final Structured JSON

    Steps:
    1.Node: (Draft Node) Converts the text into structured JSON.
    2.Node: (Critique Node) Reviws the generated JSON and identifies potential weaknesses.
    3.Node: (Repair Node) Improves the Json based on the second node and make sures that it follows the schema.

## Schema
Recipes are stored using a structured schema witht he following fields:

    - `rec_name`
    - `description`
    - `vars`
        -`var_name`
        -`servings`
        -`ingredients`
        -`steps`

    Ingredients:
        -name
        -quantity
        -unit
        -notes

    Steps:
        -order
        -instructions
        -duration_sec

## DataSet
    The dataset contains 15 recipes in plain text format.
    Location: data/recipes/

## Running the Agent    
    install the requirements: pip install -r requirements.txt

## Run the agent
    python app.py

    Paste a recipe text and the system will return structured JSON.

## Batch Evaulation

    To test the agent with the dataset: pyhton test_recipes.py
    The generated structured recipes will be saved to: outputs/results/
    Each input recipe generates a corresponding JSON file.

## Evaulation

    This agent was tested on 15 recipes. The system succesfully generated structured outputs for the majority of recipes.
    Some recipes required repair due to:
        -missing fields
        -optional ingredient quanities
        -variations in input formating




