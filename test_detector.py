from detector import clean, predict, score


def test_obvious_scam():
    assert predict("URGENT: verify your account") == "scam"


def test_coffee_is_not_a_fee():
    assert score("Coffee and feedback at 3 pm?") == 0


def test_clean_drops_duplicates():
    row = {"message": "Hello ", "label": "LEGIT"}
    assert len(clean([row, row])) == 1
