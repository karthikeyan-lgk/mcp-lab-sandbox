from src.search import find


def test_accents():
    assert find(['Crème brûlée'], 'creme') == ['Crème brûlée']
