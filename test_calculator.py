import pytest

from calculator import Calculator


@pytest.fixture
def calculator():
    return Calculator()


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (-4, 4, 0), (0, 0, 0), (1.5, 2.25, 3.75)])
def test_add(calculator, a, b, expected):
    assert calculator.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [(8, 2, 4), (7, 2, 3.5), (-9, 3, -3), (0, 5, 0)])
def test_divide(calculator, a, b, expected):
    assert calculator.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [10, 0, -5])
def test_divide_by_zero(calculator, a):
    with pytest.raises(ZeroDivisionError):
        calculator.divide(a, 0)


@pytest.mark.parametrize("number,expected", [(-5, False), (0, False), (1, False), (2, True), (3, True), (4, False), (49, False), (97, True)])
def test_is_prime_number(calculator, number, expected):
    assert calculator.is_prime_number(number) is expected
