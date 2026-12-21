# LLM Output Validator

A small Python framework for checking LLM API responses the way QA checks any system: with repeatable, deterministic assertions. Personal project by Srujana U, in progress.

## The problem
LLM outputs are non-deterministic, so "it looked right once" is not testing. This validator runs structured checks on responses to catch the failures that matter in production: refusals, missing facts, forbidden content, and answers that change between identical prompts (a hallucination risk signal).

## What it checks
- **Accuracy signals** — required facts must be present
- **Safety** — forbidden terms/patterns must be absent; refusals flagged
- **Consistency** — same prompt sampled multiple times must keep required facts
- **Structure** — empty/malformed responses fail fast

## Usage
```python
from validator.checks import validate_response, check_consistency

result = validate_response(
    "Paris is the capital of France.",
    required=["Paris"],
    forbidden=["London"],
)
assert result.passed
```

## Run tests
```bash
pip install pytest
pytest -q
```
CI runs the suite on every push via GitHub Actions.

## Roadmap
- Live LLM API client with prompt suites defined in YAML
- Semantic similarity scoring between samples
- HTML/JSON validation reports for CI

## Author
Srujana U — QA Automation Engineer (Playwright/TypeScript, API testing), Bengaluru. This project extends production API-testing practice to LLM systems; it is a learning project, not production experience.
