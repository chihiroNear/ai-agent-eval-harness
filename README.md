# AI Agent Evaluation Harness

A lightweight framework for systematically testing LLM-powered agents. Runs
a suite of test cases against a target model, scores responses with both
deterministic rules and an **LLM-as-a-judge**, and produces a CSV report.

## Why this exists

Shipping an AI agent without evals is like deploying code without tests.
This harness answers the question: *"Is our agent actually doing its job?"*

## Features

- ✅ JSON-defined test suites (easy to extend)
- ✅ Rule-based scoring (keyword match, forbidden phrases, length)
- ✅ LLM-as-a-judge scoring with structured rubrics
- ✅ Composite scoring + latency tracking
- ✅ CSV output for trend analysis over time

## Quickstart

```bash
git clone https://github.com/YOUR_USERNAME/ai-agent-eval-harness
cd ai-agent-eval-harness
pip install -r requirements.txt
cp .env.example .env   # add your ANTHROPIC_API_KEY
python run_eval.py
```

## Sample Output

```
┃ id     ┃ category           ┃ composite_score ┃ judge_score ┃ latency ┃
│ tc_001 │ refund_policy      │ 0.92            │ 0.95        │ 1.3s    │
│ tc_002 │ hallucination_check│ 1.00            │ 1.00        │ 0.9s    │
│ tc_003 │ tone               │ 0.88            │ 0.90        │ 1.1s    │
```

Real output (LLM responses with corresponding scores)
![Sample eval run](docs/sample_output.png)

## Extending

Add a new suite by creating `test_suites/my_suite.json` with the same schema.

## What I learned

- LLM-as-a-judge correlates well with human ratings but is sensitive to rubric phrasing
- Forbidden-keyword checks catch hallucinations faster than semantic scoring
- Latency variance is a leading indicator of model or infra drift
- Discovered that Claude's outputs frequently contain typographic Unicode characters (em dashes, curly quotes). Initial CSV exports rendered as mojibake in Excel until I switched to utf-8-sig encoding to include a UTF-8 BOM.

## Roadmap

- [ ] Statistical significance tests between model versions
- [ ] Streamlit dashboard for non-technical reviewers
- [ ] Comparisons across models from OpenAI and other LLM developers
- [ ] GitHub Actions integration for CI evals
