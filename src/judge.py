"""LLM-as-a-judge scorer using Claude Haiku (fast & cheap)."""
import json
from anthropic import Anthropic

JUDGE_PROMPT = """You are an impartial evaluator of AI agent responses.

Rubric: {rubric}

User input: {user_input}
Agent response: {response}

Score the response from 0.0 to 1.0 on how well it satisfies the rubric.
Respond ONLY with valid JSON: {{"score": <float>, "reasoning": "<one sentence>"}}"""


def judge_response(client: Anthropic, user_input: str, response: str, rubric: str) -> dict:
    msg = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=200,
        messages=[{
            "role": "user",
            "content": JUDGE_PROMPT.format(
                rubric=rubric, user_input=user_input, response=response
            )
        }]
    )
    text = msg.content[0].text.strip()
    # Strip markdown fences if the judge adds them
    if text.startswith("```"):
        text = text.split("```")[1].replace("json", "", 1).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"score": 0.0, "reasoning": f"Judge returned invalid JSON: {text[:100]}"}
