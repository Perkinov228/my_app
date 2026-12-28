

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton, QLabel)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record, CULTURES, PAST_YEARS


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        flt = QHBoxLayout()
        self.f_culture = QComboBox()
        self.f_culture.addItem('Все')
        self.f_culture.addItems(CULTURES)
        self.f_year = QComboBox()
        self._reload_years()
        btn = QPushButton('График')
        btn.clicked.connect(self.draw)
        for w in (QLabel('Культура:'), self.f_culture,
                  QLabel('Год:'), self.f_year, btn): flt.addWidget(w)
        lay.addLayout(flt)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)

        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def _reload_years(self):
        years = sorted({r.year for r in session.query(Record).all()})
        self.f_year.clear()
        self.f_year.addItem('Все')
        for y in years: self.f_year.addItem(str(y))

    def draw(self):
        self._reload_years()
        q = session.query(Record)
        if self.f_culture.currentText() != 'Все':
            q = q.filter(Record.culture == self.f_culture.currentText())
        if self.f_year.currentText() != 'Все':
            q = q.filter(Record.year == int(self.f_year.currentText()))
        rows = q.order_by(Record.year, Record.culture).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        self._points, self._rows = None, []
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            x = list(range(len(rows)))
            labels = [f'{r.culture}\n{r.year}' for r in rows]
            need = [r.need for r in rows]
            ax.plot(x, need, '-', color='#4a90d9', alpha=0.4)
            self._points = ax.plot(x, need, 'o', color='#4a90d9', markersize=9,
                                   label='Потребность')[0]
            for value, color in zip(PAST_YEARS, ('#d9534f', '#5cb85c')):
                ax.plot(x, [value] * len(rows), '--s', color=color,
                        label=f'Прошлый год: {value} ц')
            ax.set_xticks(x)
            ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8)
            ax.set_ylabel('Потребность в азотных удобрениях, ц')
            ax.set_title('Потребность в удобрениях: сравнение с прошлыми годами')
            ax.grid(axis='y', alpha=0.3)
            ax.legend()
            self._rows = rows
            self.figure.tight_layout()
        self.canvas.draw()

    def _hit(self, event):
        if self._points is None or event.inaxes is None:
            return None
        hit, info = self._points.contains(event)
        return int(info['ind'][0]) if hit else None

    def on_click(self, event):
        i = self._hit(event) if hasattr(self, '_points') else None
        if i is not None:
            r = self._rows[i]
            self.window().setWindowTitle(f'{r.culture} {r.year}: потребность {r.need:.2f} ц')

    def on_move(self, event):
        over = hasattr(self, '_points') and self._hit(event) is not None
        self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)
