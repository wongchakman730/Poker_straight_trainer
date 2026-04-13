from cli.app import parse_input, score_answer


def test_parse_input_normal():
    result = parse_input("57, T7")
    assert ("5", "7") in result
    assert ("7", "T") in result


def test_parse_input_none():
    assert parse_input("none") == set()
    assert parse_input("") == set()


def test_parse_input_case_insensitive():
    result = parse_input("t7")
    assert ("7", "T") in result


def test_score_answer():
    user = {("5", "7"), ("7", "T")}
    correct = {("5", "7"), ("6", "8")}
    got, missed, wrong = score_answer(user, correct)
    assert got == {("5", "7")}
    assert missed == {("6", "8")}
    assert wrong == {("7", "T")}
