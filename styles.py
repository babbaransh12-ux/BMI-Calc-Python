"""
styles.py
Holds custom Qt Style Sheets (QSS) for Dark and Light themes.
"""

DARK_STYLE = """
/* Global Styles */
QWidget {
    background-color: #0f172a; /* Deep Slate 900 */
    color: #f8fafc; /* Slate 50 */
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    font-size: 13px;
}

/* Main Window */
QMainWindow {
    background-color: #0f172a;
}

/* Group Boxes and Containers */
QFrame#cardFrame, QGroupBox {
    background-color: #1e293b; /* Slate 800 */
    border: 1px solid #334155; /* Slate 700 */
    border-radius: 12px;
    padding: 15px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 10px;
    margin-top: -8px;
    margin-left: 10px;
    font-weight: bold;
    color: #6366f1; /* Indigo 500 */
    background-color: #1e293b;
    border-radius: 4px;
}

/* Tabs */
QTabWidget::pane {
    border: 1px solid #334155;
    border-radius: 8px;
    top: -1px;
    background-color: #1e293b;
}

QTabBar::tab {
    background-color: #0f172a;
    color: #94a3b8; /* Slate 400 */
    border: 1px solid #334155;
    border-bottom: none;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    padding: 10px 20px;
    margin-right: 4px;
    font-weight: 600;
}

QTabBar::tab:hover {
    background-color: #1e293b;
    color: #f8fafc;
}

QTabBar::tab:selected {
    background-color: #1e293b;
    color: #6366f1;
    border-bottom: 2px solid #6366f1;
    font-weight: bold;
}

/* Inputs (LineEdits, SpinBoxes) */
QLineEdit, QDoubleSpinBox, QSpinBox, QComboBox {
    background-color: #0f172a;
    border: 1px solid #334155;
    border-radius: 6px;
    padding: 8px 12px;
    color: #f8fafc;
    selection-background-color: #6366f1;
}

QLineEdit:focus, QDoubleSpinBox:focus, QSpinBox:focus, QComboBox:focus {
    border: 2px solid #6366f1;
    outline: none;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 25px;
    border-left-width: 0px;
    border-top-right-radius: 6px;
    border-bottom-right-radius: 6px;
}

QComboBox::down-arrow {
    image: none;
    border: none;
}

/* Buttons */
QPushButton {
    background-color: #6366f1; /* Indigo 500 */
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: bold;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #4f46e5; /* Indigo 600 */
}

QPushButton:pressed {
    background-color: #3730a3; /* Indigo 800 */
}

QPushButton:disabled {
    background-color: #475569;
    color: #94a3b8;
}

/* Secondary Button style */
QPushButton#secondaryButton {
    background-color: #334155; /* Slate 700 */
    color: #f8fafc;
    border: 1px solid #475569;
}

QPushButton#secondaryButton:hover {
    background-color: #475569; /* Slate 600 */
}

QPushButton#secondaryButton:pressed {
    background-color: #1e293b;
}

/* Sliders */
QSlider::groove:horizontal {
    border: 1px solid #334155;
    height: 6px;
    background: #0f172a;
    margin: 0px;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background: #6366f1;
    border: 1px solid #4f46e5;
    width: 18px;
    height: 18px;
    margin: -6px 0;
    border-radius: 9px;
}

QSlider::handle:horizontal:hover {
    background: #4f46e5;
}

/* Table Widget */
QTableWidget {
    background-color: #0f172a;
    border: 1px solid #334155;
    gridline-color: #334155;
    border-radius: 8px;
    font-size: 12px;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #1e293b;
}

QTableWidget::item:selected {
    background-color: #312e81; /* Deep Indigo */
    color: #ffffff;
}

QHeaderView::section {
    background-color: #1e293b;
    color: #94a3b8;
    padding: 8px;
    border: none;
    border-bottom: 2px solid #334155;
    font-weight: bold;
}

/* ScrollBars */
QScrollBar:vertical {
    border: none;
    background: #0f172a;
    width: 10px;
    margin: 0px 0px 0px 0px;
}

QScrollBar::handle:vertical {
    background: #334155;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #475569;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

/* Labels */
QLabel {
    background: transparent;
}

QLabel#titleLabel {
    font-size: 24px;
    font-weight: bold;
    color: #ffffff;
}

QLabel#bmiLabel {
    font-size: 48px;
    font-weight: 800;
    color: #6366f1;
}

QLabel#categoryLabel {
    font-size: 18px;
    font-weight: 600;
}

QLabel#infoLabel {
    color: #94a3b8;
}

/* Tooltips */
QToolTip {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #334155;
    border-radius: 4px;
    padding: 5px;
}
"""

LIGHT_STYLE = """
/* Global Styles */
QWidget {
    background-color: #f8fafc; /* Slate 50 */
    color: #0f172a; /* Slate 900 */
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    font-size: 13px;
}

/* Main Window */
QMainWindow {
    background-color: #f8fafc;
}

/* Group Boxes and Containers */
QFrame#cardFrame, QGroupBox {
    background-color: #ffffff;
    border: 1px solid #e2e8f0; /* Slate 200 */
    border-radius: 12px;
    padding: 15px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 10px;
    margin-top: -8px;
    margin-left: 10px;
    font-weight: bold;
    color: #4f46e5; /* Indigo 600 */
    background-color: #ffffff;
    border-radius: 4px;
}

/* Tabs */
QTabWidget::pane {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    top: -1px;
    background-color: #ffffff;
}

QTabBar::tab {
    background-color: #f1f5f9; /* Slate 100 */
    color: #64748b; /* Slate 500 */
    border: 1px solid #e2e8f0;
    border-bottom: none;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    padding: 10px 20px;
    margin-right: 4px;
    font-weight: 600;
}

QTabBar::tab:hover {
    background-color: #e2e8f0;
    color: #0f172a;
}

QTabBar::tab:selected {
    background-color: #ffffff;
    color: #4f46e5;
    border-bottom: 2px solid #4f46e5;
    font-weight: bold;
}

/* Inputs (LineEdits, SpinBoxes) */
QLineEdit, QDoubleSpinBox, QSpinBox, QComboBox {
    background-color: #f8fafc;
    border: 1px solid #cbd5e1; /* Slate 300 */
    border-radius: 6px;
    padding: 8px 12px;
    color: #0f172a;
    selection-background-color: #4f46e5;
}

QLineEdit:focus, QDoubleSpinBox:focus, QSpinBox:focus, QComboBox:focus {
    border: 2px solid #4f46e5;
    outline: none;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 25px;
    border-left-width: 0px;
    border-top-right-radius: 6px;
    border-bottom-right-radius: 6px;
}

QComboBox::down-arrow {
    image: none;
    border: none;
}

/* Buttons */
QPushButton {
    background-color: #4f46e5; /* Indigo 600 */
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: bold;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #4338ca; /* Indigo 700 */
}

QPushButton:pressed {
    background-color: #312e81; /* Indigo 900 */
}

QPushButton:disabled {
    background-color: #cbd5e1;
    color: #64748b;
}

/* Secondary Button style */
QPushButton#secondaryButton {
    background-color: #e2e8f0; /* Slate 200 */
    color: #0f172a;
    border: 1px solid #cbd5e1;
}

QPushButton#secondaryButton:hover {
    background-color: #cbd5e1; /* Slate 300 */
}

QPushButton#secondaryButton:pressed {
    background-color: #94a3b8;
}

/* Sliders */
QSlider::groove:horizontal {
    border: 1px solid #cbd5e1;
    height: 6px;
    background: #f1f5f9;
    margin: 0px;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background: #4f46e5;
    border: 1px solid #4338ca;
    width: 18px;
    height: 18px;
    margin: -6px 0;
    border-radius: 9px;
}

QSlider::handle:horizontal:hover {
    background: #4338ca;
}

/* Table Widget */
QTableWidget {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    gridline-color: #e2e8f0;
    border-radius: 8px;
    font-size: 12px;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #f1f5f9;
}

QTableWidget::item:selected {
    background-color: #e0e7ff; /* Light Indigo */
    color: #3730a3;
}

QHeaderView::section {
    background-color: #f1f5f9;
    color: #475569;
    padding: 8px;
    border: none;
    border-bottom: 2px solid #e2e8f0;
    font-weight: bold;
}

/* ScrollBars */
QScrollBar:vertical {
    border: none;
    background: #f8fafc;
    width: 10px;
    margin: 0px 0px 0px 0px;
}

QScrollBar::handle:vertical {
    background: #cbd5e1;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #94a3b8;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

/* Labels */
QLabel {
    background: transparent;
}

QLabel#titleLabel {
    font-size: 24px;
    font-weight: bold;
    color: #0f172a;
}

QLabel#bmiLabel {
    font-size: 48px;
    font-weight: 800;
    color: #4f46e5;
}

QLabel#categoryLabel {
    font-size: 18px;
    font-weight: 600;
}

QLabel#infoLabel {
    color: #64748b;
}

/* Tooltips */
QToolTip {
    background-color: #ffffff;
    color: #0f172a;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 5px;
}
"""
