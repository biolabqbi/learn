from src.main import sum_two

def test_sum_two_ints():
    assert sum_two(2, 3) == 5

def test_sum_two_floats():
    assert abs(sum_two(2.5, 0.5) - 3.0) < 1e-9
