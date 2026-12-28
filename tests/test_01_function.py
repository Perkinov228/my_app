import pytest
from input_tab import InputTab


def test_need_formula():
    tab = InputTab()
    tab.culture.setCurrentText('Пшеница')         # норма 100
    tab.area.setText('34')
    assert tab._need() == pytest.approx(10000.0)   # 34 * 100 / 0.34


def test_need_barley_and_corn():
    tab = InputTab()
    tab.culture.setCurrentText('Ячмень')          # норма 60
    tab.area.setText('17')
    assert tab._need() == pytest.approx(3000.0)    # 17 * 60 / 0.34
    tab.culture.setCurrentText('Кукуруза')        # норма 10
    tab.area.setText('34')
    assert tab._need() == pytest.approx(1000.0)    # 34 * 10 / 0.34


def test_need_invalid_returns_none():
    tab = InputTab()
    tab.area.setText('0')
    assert tab._need() is None
    tab.area.setText('abc')
    assert tab._need() is None
