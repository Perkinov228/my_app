import pytest
from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database


def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)

    tab = InputTab()
    tab.culture.setCurrentText('Пшеница')
    tab.year.setText('2025')
    tab.area.setText('34')
    tab.save()

    records = database.session.query(database.Record).all()
    assert len(records) == 1
    r = records[0]
    assert r.culture == 'Пшеница'
    assert r.year == 2025
    assert r.area == 34
    assert r.norm == 100
    assert r.need == pytest.approx(10000.0)
    assert r.basic == pytest.approx(5000.0)
    assert r.sowing == pytest.approx(2500.0)
    assert r.top_dress == pytest.approx(2500.0)


def test_norm_taken_from_reference():
    tab = InputTab()
    tab.culture.setCurrentText('Ячмень')
    assert tab.norm.text() == '60'
    tab.culture.setCurrentText('Пшеница')
    assert tab.norm.text() == '100'
    tab.culture.setCurrentText('Кукуруза')
    assert tab.norm.text() == '10'
