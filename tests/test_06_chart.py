from matplotlib.backend_bases import MouseEvent
from chart_tab import ChartTab
import database


def _add_records(sess):
    sess.add(database.Record(culture='Пшеница', year=2025, area=34, norm=100, need=10000.0,
                             basic=5000.0, sowing=2500.0, top_dress=2500.0))
    sess.add(database.Record(culture='Ячмень', year=2025, area=17, norm=60, need=3000.0,
                             basic=1500.0, sowing=750.0, top_dress=750.0))
    sess.commit()


def test_draw_uses_filters(clean_db):
    _add_records(clean_db)
    tab = ChartTab()

    tab.f_culture.setCurrentText('Все')
    tab.draw()
    assert len(tab._rows) == 2

    tab.f_culture.setCurrentText('Пшеница')
    tab.draw()
    assert len(tab._rows) == 1


def test_click_on_point_sets_window_title(clean_db):
    _add_records(clean_db)
    tab = ChartTab()
    tab.draw()

    ax = tab.figure.axes[0]
    row = tab._rows[0]
    x, y = ax.transData.transform((0, row.need))        # координаты первой точки в пикселях
    tab.on_click(MouseEvent('button_press_event', tab.canvas, x, y, button=1))

    assert row.culture in tab.windowTitle()
    assert f'{row.need:.2f}' in tab.windowTitle()
