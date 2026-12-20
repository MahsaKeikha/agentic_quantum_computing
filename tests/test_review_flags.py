from safety.policy import REQUIRED_REVIEWS, check


def test_review_flags_require_explicit_boolean_approval():
    complete = dict.fromkeys(REQUIRED_REVIEWS, True)
    assert check(complete)["allowed"] is True

    for key in REQUIRED_REVIEWS:
        for value in ("false", "true", 1, None):
            decision = check({**complete, key: value})
            assert decision["allowed"] is False, (key, value)
            assert key in decision["missing"]
