from input_tab import InputTab


def test_calc_buttons_fill_result_fields():
    tab = InputTab()
    tab.culture.setCurrentText('Пшеница')
    tab.area.setText('34')

    tab.calc()
    tab.calc_basic()
    tab.calc_sowing()
    tab.calc_top()

    assert '10000.00' in tab.need.text()         # общая потребность
    assert '5000.00' in tab.basic.text()         # 50 %
    assert '2500.00' in tab.sowing.text()        # 25 %
    assert '2500.00' in tab.top_dress.text()     # 25 %
