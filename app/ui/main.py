import sys

import app.services.tenants_service  # noqa: F401
import app.services.orgs_service     # noqa: F401

from PySide6.QtWidgets import QApplication

from app.db import init_pool
from app.ui.main_window import MainWindow
from app.ui.theme import DARK_APP_QSS, apply_dark_palette


CALENDAR_QSS = """
/* Календарь-попап (QDateEdit calendarPopup): тёмная тема во всех разделах.
   Раньше здесь был белый фон — из-за него в разделе «Площадки» (закрытия)
   и в других диалогах календарь выглядел белым с белыми цифрами. */
QCalendarWidget {
    background: #0b1220;
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 10px;
}

QCalendarWidget QWidget {
    background: #0f172a;
    color: rgba(226, 232, 240, 0.92);
}

QCalendarWidget QWidget#qt_calendar_navigationbar {
    background: #0f172a;
    border-bottom: 1px solid rgba(255, 255, 255, 0.10);
    min-height: 34px;
}

QCalendarWidget QToolButton {
    color: rgba(255, 255, 255, 0.90);
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 8px;
    font-weight: 700;
    padding: 4px 8px;
    min-width: 20px;
    min-height: 20px;
}

QCalendarWidget QToolButton:hover {
    background: rgba(255, 255, 255, 0.12);
    border-color: rgba(255, 255, 255, 0.22);
}

QCalendarWidget QToolButton::menu-indicator {
    image: none;
    width: 0px;
}

QCalendarWidget QSpinBox {
    background: #0b1220;
    color: rgba(255, 255, 255, 0.92);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 8px;
    padding: 2px 6px;
    font-weight: 700;
}

QCalendarWidget QMenu {
    background: #0b1220;
    color: rgba(255, 255, 255, 0.90);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 8px;
    padding: 4px;
}

QCalendarWidget QMenu::item:selected {
    background: rgba(99, 102, 241, 0.35);
    border-radius: 6px;
}

QCalendarWidget QAbstractItemView {
    background: #0b1220;
    color: rgba(255, 255, 255, 0.88);
    selection-background-color: rgba(99, 102, 241, 0.45);
    selection-color: rgba(255, 255, 255, 0.95);
    alternate-background-color: #0b1220;
    outline: 0;
    border: none;
    font-size: 13px;
}

QCalendarWidget QAbstractItemView::item {
    padding: 5px;
    border: none;
}

QCalendarWidget QAbstractItemView::item:hover {
    background: rgba(255, 255, 255, 0.08);
    border-radius: 6px;
}

QCalendarWidget QAbstractItemView::item:selected {
    background: rgba(99, 102, 241, 0.45);
    color: rgba(255, 255, 255, 0.95);
}

QCalendarWidget QAbstractItemView:disabled {
    color: rgba(226, 232, 240, 0.30);
}

QCalendarWidget QHeaderView::section {
    background: #0f172a;
    color: rgba(226, 232, 240, 0.70);
    border: none;
    padding: 4px;
    font-weight: 700;
}
"""


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # тёмная палитра — иначе на macOS остаётся светлая системная,
    # и полупрозрачные фоны из QSS дают мутно-серый цвет
    apply_dark_palette(app)

    # ОДИН раз задаём весь стиль приложению
    app.setStyleSheet(DARK_APP_QSS + "\n" + CALENDAR_QSS)

    init_pool(minconn=1, maxconn=5)

    mw = MainWindow()

    # вписываем главное окно в экран ноутбука
    from app.ui.fit_screen import fit_dialog_to_screen
    fit_dialog_to_screen(mw, width=1100, height=700)

    mw.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
