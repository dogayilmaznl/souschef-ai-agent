draft_prompt = """
### Role
You are a system that converts recipes into a structured JSON.

### Recipe Text
{recipe_text}

### Task
Convert the recipe text into a structured JSON object.

### Rules
- Follow the schema exactly.
- Output must be valid JSON and nothing else.
- If servings are not mentioned, use 2.
- If duration is not mentioned, use 0.
- The final JSON must contain exactly: rec_name, description, vars.
- Ingredients and steps must be inside vars[0]


### Output Format (JSON)
{{
  "rec_name": "string",
  "description": "string",
  "vars": [
    {{
      "var_name": "string",
      "servings": 2,
      "ingredients": [
        {{
          "name": "string",
          "quantity": "string",
          "unit": "string",
          "notes": "string"
        }}
      ],
      "steps": [
        {{
          "order": 1,
          "instructions": "string",
          "duration_sec": 0
        }}
      ]
    }}
  ]
}}
"""

critique_prompt = """
### Role
You are reviewing a structured JSON (recipes)

### Candidate JSON
{candidate_json}

### Task
Review the JSON and provide constructive feedback.

### Rules
- Focus on clarity, structure, and completeness.
- Do not rewrite the JSON.
- Output must be valid JSON and nothing else.

### Output Format (JSON)
{{
  "strengths": ["..."],
  "weaknesses": ["..."],
  "uncertainties": ["..."]
}}
"""

repair_prompt = """
### Role
You are improving the structured recipe JSON based on the feedback.

### Recipe Text
{recipe_text}

### Candidate JSON
{candidate_json}

### Feedback
- Strengths: {strengths}
- Weaknesses: {weaknesses}
- Uncertainties: {uncertainties}

### Task
Return an improved version of the JSON.

### Rules
- Fix issues mentioned in the feedback.
- Follow the schema exactly.
- Output must be valid JSON and nothing else.
- If servings are not mentioned, use 2.
- If duration is not mentioned, use 0.
 The final JSON must contain exactly: rec_name, description, vars.
- Ingredients and steps must be inside vars[0]

### Output Format
Return ONLY the improved JSON object.
"""
