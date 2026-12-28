
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QLineEdit,
                             QPushButton, QLabel, QMessageBox)
from database import (session, Record, CULTURES, NORMS, N_SHARE,
                      SHARE_BASIC, SHARE_SOWING, SHARE_TOP)


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        self.search = QLineEdit()
        self.search.setPlaceholderText('Поиск по культуре')
        self.culture = QComboBox()
        self.culture.addItems(CULTURES)
        self.year = QLineEdit()
        self.year.setPlaceholderText('Год')
        self.area = QLineEdit()
        self.area.setPlaceholderText('Площадь, га')
        self.norm = QLineEdit()
        self.norm.setReadOnly(True)


        self.need = QLineEdit()
        self.basic = QLineEdit()
        self.sowing = QLineEdit()
        self.top_dress = QLineEdit()
        for e in (self.need, self.basic, self.sowing, self.top_dress):
            e.setReadOnly(True)


        for lbl, w in [('Поиск культуры:', self.search), ('Культура:', self.culture),
                       ('Год:', self.year), ('Площадь, га:', self.area),
                       ('Норма внесения:', self.norm),
                       ('Общая потребность, ц:', self.need),
                       ('Основное внесение, ц:', self.basic),
                       ('Припосевное, ц:', self.sowing),
                       ('Подкормка, ц:', self.top_dress)]:
            row = QHBoxLayout()
            row.addWidget(QLabel(lbl))
            row.addWidget(w)
            lay.addLayout(row)


        for text, handler in [('Расчёт потребности', self.calc),
                              ('Основное внесение', self.calc_basic),
                              ('Припосевное', self.calc_sowing),
                              ('Подкормка', self.calc_top),
                              ('Сохранить в БД', self.save)]:
            b = QPushButton(text)
            b.clicked.connect(handler)
            lay.addWidget(b)
        lay.addStretch()


        self.search.textChanged.connect(self._filter_cultures)
        self.culture.currentTextChanged.connect(self._set_norm)
        self._set_norm()

    def _filter_cultures(self):
        text = self.search.text().strip().lower()
        current = self.culture.currentText()
        self.culture.clear()
        self.culture.addItems([c for c in CULTURES if text in c.lower()])
        i = self.culture.findText(current)
        if i >= 0:
            self.culture.setCurrentIndex(i)

    def _set_norm(self):
        self.norm.setText(str(NORMS.get(self.culture.currentText(), '')))

    def _need(self):
        try:
            area = float(self.area.text().replace(',', '.'))
            norm = NORMS[self.culture.currentText()]
            if area <= 0:
                return None
            return area * norm / N_SHARE
        except (ValueError, KeyError):
            return None

    def _show(self, field, share):
        need = self._need()
        if need is None:
            QMessageBox.warning(self, 'Ошибка', 'Выберите культуру и введите площадь (число > 0)')
        else:
            field.setText(f'{need * share:.2f}')

    def calc(self):
        self._show(self.need, 1)

    def calc_basic(self):
        self._show(self.basic, SHARE_BASIC)

    def calc_sowing(self):
        self._show(self.sowing, SHARE_SOWING)

    def calc_top(self):
        self._show(self.top_dress, SHARE_TOP)

    def save(self):
        need = self._need()
        if need is None or not self.year.text().strip().isdigit():
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')
            return
        culture = self.culture.currentText()
        session.add(Record(culture=culture,
                           year=int(self.year.text()),
                           area=float(self.area.text().replace(',', '.')),
                           norm=NORMS[culture],
                           need=need,
                           basic=need * SHARE_BASIC,
                           sowing=need * SHARE_SOWING,
                           top_dress=need * SHARE_TOP))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
        for e in (self.year, self.area, self.need, self.basic, self.sowing, self.top_dress):
            e.clear()
