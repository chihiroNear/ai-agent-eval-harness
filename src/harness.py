"""Core eval harness: runs test cases against a model and scores results."""
import json
import time
from pathlib import Path
from anthropic import Anthropic
from src.scorers import score_all
from src.judge import judge_response


def load_suite(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def run_agent(client: Anthropic, model: str, system: str, user_input: str) -> str:
    msg = client.messages.create(
        model=model,
        max_tokens=500,
        system=system,
        messages=[{"role": "user", "content": user_input}]
    )
    return msg.content[0].text


def run_suite(suite_path: str, model: str, use_judge: bool = True) -> list[dict]:
    client = Anthropic()
    suite = load_suite(suite_path)
    results = []

    for tc in suite["test_cases"]:
        start = time.time()
        try:
            response = run_agent(client, model, suite["system_prompt"], tc["input"])
            error = None
        except Exception as e:
            response, error = "", str(e)

        latency = time.time() - start
        rule_scores = score_all(response, tc) if response else {
            "keyword_score": 0.0, "forbidden_score": 0.0, "length_score": 0.0
        }

        judge_result = {"score": None, "reasoning": "skipped"}
        if use_judge and response:
            judge_result = judge_response(client, tc["input"], response, tc["rubric"])

        # Composite score: average of rule-based + judge (if present)
        rule_avg = sum(rule_scores.values()) / len(rule_scores)
        composite = (rule_avg + judge_result["score"]) / 2 if judge_result["score"] is not None else rule_avg

        results.append({
            "id": tc["id"],
            "category": tc["category"],
            "input": tc["input"],
            "response": response,
            "error": error,
            "latency_sec": round(latency, 2),
            **rule_scores,
            "judge_score": judge_result["score"],
            "judge_reasoning": judge_result["reasoning"],
            "composite_score": round(composite, 3),
        })
    return results