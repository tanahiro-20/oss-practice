# test_calc.py に追加（先頭の import も from calc import add, sub に変える）
from calc import add

def test_add():
    assert add(2, 3) == 5