import pytest
from app.utils.check_data import check_total_cost

def test_invalid_zero():
    with pytest.raises(ValueError):
        check_total_cost(0)

def test_class_1_min():
    assert check_total_cost(1) == 10

def test_class_1_max():
    assert check_total_cost(100) == 1000

def test_class_2_min():
    assert check_total_cost(101) == 101 * 9

def test_class_2_max():
    assert check_total_cost(200) == 200 * 9

def test_class_3_min():
    assert check_total_cost(201) == 201 * 8

def test_class_3_max():
    assert check_total_cost(300) == 300 * 8

def test_class_4_min():
    assert check_total_cost(301) == 301 * 7

def test_large_order():
    assert check_total_cost(1000) == 1000 * 7