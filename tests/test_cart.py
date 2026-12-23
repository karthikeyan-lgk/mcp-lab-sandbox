from src.cart import line_total


def test_line_total():
    assert line_total(2.5, 2) == 5.0
