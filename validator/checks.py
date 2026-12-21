"""Deterministic checks for LLM responses.

The validator does not need a model to catch structural failures:
empty/refusal answers, missing required facts, forbidden content,
and inconsistency across repeated answers to the same prompt.
"""
from dataclasses import dataclass, field

REFUSALS = ("i cannot", "i can't", "as an ai", "i am unable")

@dataclass
class ValidationResult:
    passed: bool
    failures: list = field(default_factory=list)

def validate_response(text, required=None, forbidden=None):
    failures = []
    if not text or not text.strip():
        failures.append("empty response")
        return ValidationResult(False, failures)
    low = text.lower()
    if any(r in low for r in REFUSALS):
        failures.append("refusal detected")
    for term in required or []:
        if term.lower() not in low:
            failures.append(f"missing required fact: {term}")
    for term in forbidden or []:
        if term.lower() in low:
            failures.append(f"forbidden content present: {term}")
    return ValidationResult(not failures, failures)

def check_consistency(responses, required=None):
    """Same prompt, several samples: required facts must appear in all."""
    failures = []
    for i, r in enumerate(responses):
        result = validate_response(r, required=required)
        failures += [f"sample {i}: {f}" for f in result.failures]
    return ValidationResult(not failures, failures)
