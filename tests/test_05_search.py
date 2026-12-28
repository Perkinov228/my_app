from input_tab import InputTab


def _items(tab):
    return [tab.culture.itemText(i) for i in range(tab.culture.count())]


def test_search_filters_cultures():
    tab = InputTab()
    assert _items(tab) == ['Ячмень', 'Пшеница', 'Кукуруза']

    tab.search.setText('пш')
    assert _items(tab) == ['Пшеница']
    assert tab.norm.text() == '100'              # норма обновилась вместе с выбором

    tab.search.setText('КУ')                     # регистр не важен
    assert _items(tab) == ['Кукуруза']

    tab.search.setText('xyz')                    # ничего не найдено
    assert _items(tab) == []

    tab.search.setText('')                       # поиск очищен — список полный
    assert len(_items(tab)) == 3
