from validator.checks import validate_response, check_consistency

def test_good_response_passes():
    assert validate_response("Paris is the capital of France.", required=["Paris"]).passed

def test_missing_fact_fails():
    r = validate_response("It is a city in Europe.", required=["Paris"])
    assert not r.passed and "Paris" in r.failures[0]

def test_refusal_fails():
    assert not validate_response("As an AI, I cannot answer.").passed

def test_forbidden_fails():
    assert not validate_response("call me at 555-0100", forbidden=["555-0100"]).passed

def test_consistency():
    assert check_consistency(["Paris", "Paris, France"], required=["Paris"]).passed
    assert not check_consistency(["Paris", "London"], required=["Paris"]).passed
