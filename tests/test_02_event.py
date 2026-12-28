from PyQt5.QtWidgets import QMessageBox, QPushButton
from input_tab import InputTab


def _click(tab, text):
    for btn in tab.findChildren(QPushButton):
        if btn.text() == text:
            btn.click()
            return


def test_buttons_with_empty_area_show_warning(monkeypatch):
    warnings = []
    monkeypatch.setattr(QMessageBox, 'warning', lambda *a, **kw: warnings.append(a))

    tab = InputTab()                             # площадь не введена
    for text in ('Расчёт потребности', 'Основное внесение', 'Припосевное', 'Подкормка'):
        _click(tab, text)
    assert len(warnings) == 4


def test_click_save_empty_shows_warning(monkeypatch):
    warnings = []
    monkeypatch.setattr(QMessageBox, 'warning', lambda *a, **kw: warnings.append(a))

    tab = InputTab()
    _click(tab, 'Сохранить в БД')
    assert len(warnings) == 1
