"""
widgets.py
Contains custom GUI elements:
1. BMIGauge - speed-o-meter style custom QPainter widget.
2. GenderCard - select card for Male/Female options.
3. TrendChart - integrated matplotlib widget for weight/BMI history tracking.
"""
import math
from PyQt6.QtWidgets import QWidget, QFrame, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtCore import Qt, QRectF, QPointF, pyqtSignal
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QPolygonF, QFont

import matplotlib
matplotlib.use("QtAgg")
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class BMIGauge(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.bmi = 22.0
        self.is_dark = True
        self.setMinimumSize(220, 150)
        
    def set_bmi(self, bmi: float):
        self.bmi = max(10.0, min(bmi, 45.0))
        self.update()
        
    def set_theme(self, is_dark: bool):
        self.is_dark = is_dark
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Dimensions
        width = self.width()
        height = self.height()
        
        # Semicircle center and radius
        cx = width / 2.0
        cy = height - 25.0
        radius = min(cx - 20, cy - 20)
        
        # Draw background arcs for BMI classifications
        # BMI range: 10 to 45
        # Total span: 180 degrees (from 180deg to 0deg)
        bmi_min, bmi_max = 10.0, 45.0
        angle_range = 180.0
        
        thresholds = [10.0, 18.5, 25.0, 30.0, 35.0, 45.0]
        colors = [
            QColor("#38bdf8"),  # Underweight (Cyan)
            QColor("#4ade80"),  # Normal (Green)
            QColor("#facc15"),  # Overweight (Yellow)
            QColor("#fb923c"),  # Obese Class I (Orange)
            QColor("#f87171"),  # Obese Class II & III (Red)
        ]
        
        rect = QRectF(cx - radius, cy - radius, radius * 2, radius * 2)
        pen_width = 16
        
        for i in range(len(colors)):
            val_start = thresholds[i]
            val_end = thresholds[i+1]
            
            # Map BMI to angles (180deg = Left, 0deg = Right)
            ang_start_deg = 180.0 - ((val_start - bmi_min) / (bmi_max - bmi_min) * angle_range)
            ang_end_deg = 180.0 - ((val_end - bmi_min) / (bmi_max - bmi_min) * angle_range)
            
            sweep_deg = ang_end_deg - ang_start_deg
            
            pen = QPen(colors[i])
            pen.setWidth(pen_width)
            pen.setCapStyle(Qt.PenCapStyle.FlatCap)
            painter.setPen(pen)
            
            # QPainter.drawArc takes 1/16th of a degree
            painter.drawArc(rect, int(ang_start_deg * 16), int(sweep_deg * 16))
            
        # Draw ticks and labels
        text_pen = QColor("#94a3b8") if self.is_dark else QColor("#475569")
        painter.setPen(text_pen)
        font = QFont("Segoe UI", 8)
        painter.setFont(font)
        
        for t in thresholds:
            ang_deg = 180.0 - ((t - bmi_min) / (bmi_max - bmi_min) * angle_range)
            ang_rad = math.radians(ang_deg)
            
            # Inner tick start and outer tick end
            r_inner = radius - pen_width/2 - 4
            r_outer = radius + pen_width/2 + 4
            
            x1 = cx + r_inner * math.cos(ang_rad)
            y1 = cy - r_inner * math.sin(ang_rad)
            x2 = cx + r_outer * math.cos(ang_rad)
            y2 = cy - r_outer * math.sin(ang_rad)
            
            painter.drawLine(QPointF(x1, y1), QPointF(x2, y2))
            
            # Label
            r_label = radius + 20
            lx = cx + r_label * math.cos(ang_rad) - 10
            ly = cy - r_label * math.sin(ang_rad) + 5
            painter.drawText(int(lx), int(ly), 20, 12, Qt.AlignmentFlag.AlignCenter, f"{int(t)}")
            
        # Draw needle pointing to current BMI
        bmi_clamped = max(bmi_min, min(self.bmi, bmi_max))
        needle_deg = 180.0 - ((bmi_clamped - bmi_min) / (bmi_max - bmi_min) * angle_range)
        needle_rad = math.radians(needle_deg)
        
        # Draw needle line
        needle_len = radius - 15
        nx = cx + needle_len * math.cos(needle_rad)
        ny = cy - needle_len * math.sin(needle_rad)
        
        # Create a beautiful needle polygon (triangle pointer)
        needle_color = QColor("#6366f1") if self.is_dark else QColor("#4f46e5")
        painter.setPen(QPen(needle_color, 2))
        painter.setBrush(QBrush(needle_color))
        
        side_angle_1 = needle_rad + math.radians(90)
        side_angle_2 = needle_rad - math.radians(90)
        base_w = 6.0
        
        bx1 = cx + base_w * math.cos(side_angle_1)
        by1 = cy - base_w * math.sin(side_angle_1)
        bx2 = cx + base_w * math.cos(side_angle_2)
        by2 = cy - base_w * math.sin(side_angle_2)
        
        needle_poly = QPolygonF([
            QPointF(nx, ny),
            QPointF(bx1, by1),
            QPointF(bx2, by2)
        ])
        painter.drawPolygon(needle_poly)
        
        # Center hub circle
        hub_color = QColor("#1e293b") if self.is_dark else QColor("#ffffff")
        painter.setBrush(QBrush(hub_color))
        painter.setPen(QPen(needle_color, 3))
        painter.drawEllipse(QPointF(cx, cy), 8, 8)
        
        # Value text at the center bottom
        painter.setPen(QColor("#f8fafc") if self.is_dark else QColor("#0f172a"))
        val_font = QFont("Segoe UI", 20, QFont.Weight.Bold)
        painter.setFont(val_font)
        
        bmi_rect = QRectF(cx - 60, cy - 40, 120, 30)
        painter.drawText(bmi_rect, Qt.AlignmentFlag.AlignCenter, f"{self.bmi:.1f}")


class GenderCard(QFrame):
    clicked = pyqtSignal(str)

    def __init__(self, gender_type: str, label_text: str, emoji: str, parent=None):
        super().__init__(parent)
        self.gender_type = gender_type
        self.selected = False
        
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setObjectName("cardFrame")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumSize(100, 100)
        
        # Styles
        self.is_dark = True
        self.update_styles()
        
        # Layout
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.emoji_label = QLabel(emoji)
        self.emoji_label.setStyleSheet("font-size: 36px; background: transparent;")
        self.emoji_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.text_label = QLabel(label_text)
        self.text_label.setStyleSheet("font-weight: bold; background: transparent; font-size: 14px;")
        self.text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        layout.addWidget(self.emoji_label)
        layout.addWidget(self.text_label)

    def set_theme(self, is_dark: bool):
        self.is_dark = is_dark
        self.update_styles()
        
    def update_styles(self):
        if self.is_dark:
            self.selected_style = """
                QFrame#cardFrame {
                    background-color: #312e81; /* Deep Indigo */
                    border: 2px solid #6366f1; /* Indigo 500 */
                    border-radius: 12px;
                }
                QLabel { color: #ffffff; }
            """
            self.unselected_style = """
                QFrame#cardFrame {
                    background-color: #1e293b; /* Slate 800 */
                    border: 1px solid #334155; /* Slate 700 */
                    border-radius: 12px;
                }
                QFrame#cardFrame:hover {
                    border: 1px solid #475569; /* Slate 600 */
                    background-color: #334155;
                }
                QLabel { color: #94a3b8; }
            """
        else:
            self.selected_style = """
                QFrame#cardFrame {
                    background-color: #e0e7ff; /* Light Indigo */
                    border: 2px solid #4f46e5; /* Indigo 600 */
                    border-radius: 12px;
                }
                QLabel { color: #312e81; }
            """
            self.unselected_style = """
                QFrame#cardFrame {
                    background-color: #ffffff;
                    border: 1px solid #cbd5e1; /* Slate 300 */
                    border-radius: 12px;
                }
                QFrame#cardFrame:hover {
                    border: 1px solid #94a3b8;
                    background-color: #f1f5f9;
                }
                QLabel { color: #475569; }
            """
        
        if self.selected:
            self.setStyleSheet(self.selected_style)
        else:
            self.setStyleSheet(self.unselected_style)

    def set_selected(self, selected: bool):
        self.selected = selected
        self.update_styles()
        
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.gender_type)


class TrendChart(FigureCanvas):
    def __init__(self, parent=None):
        # Create matplotlib Figure
        self.fig = Figure(figsize=(5, 3), dpi=100)
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.setParent(parent)
        
    def update_chart(self, logs: list[dict], is_dark: bool):
        self.ax.clear()
        
        if not logs:
            self.ax.text(0.5, 0.5, "No entry logs recorded yet.\nSave a log to view BMI progress.",
                         color="#94a3b8" if is_dark else "#475569",
                         ha='center', va='center', transform=self.ax.transAxes, fontsize=10)
            self._apply_fig_styles(is_dark)
            self.draw()
            return
            
        dates = [log["date"] for log in logs]
        bmis = [log["bmi"] for log in logs]
        
        # Color palettes
        line_color = "#6366f1" if is_dark else "#4f46e5"
        marker_color = "#38bdf8" if is_dark else "#0284c7"
        grid_color = "#334155" if is_dark else "#e2e8f0"
        
        # Plot lines
        self.ax.plot(dates, bmis, marker='o', markersize=6, color=line_color, 
                     markerfacecolor=marker_color, markeredgecolor=line_color, 
                     linewidth=2.5, label="BMI Index")
                     
        # Rotate dates for readable layout
        self.ax.set_xticks(range(len(dates)))
        self.ax.set_xticklabels(dates, rotation=20, ha='right', fontsize=8)
        
        # Fill colors corresponding to health zones
        # 18.5 is normal lower threshold, 25 normal upper threshold
        self.ax.axhspan(18.5, 25.0, facecolor='#22c55e', alpha=0.08, label="Normal (18.5 - 25)")
        
        # Set bounds dynamically
        min_bmi = min(bmis)
        max_bmi = max(bmis)
        self.ax.set_ylim(max(10, min_bmi - 3), min(50, max_bmi + 3))
        
        self.ax.grid(True, linestyle='--', alpha=0.5, color=grid_color)
        self.ax.set_ylabel("BMI Score", fontsize=9, fontweight='semibold')
        self.ax.legend(loc="upper left", framealpha=0.6, fontsize=8)
        
        self._apply_fig_styles(is_dark)
        self.draw()
        
    def _apply_fig_styles(self, is_dark: bool):
        bg_color = "#1e293b" if is_dark else "#ffffff"
        text_color = "#f8fafc" if is_dark else "#0f172a"
        
        self.fig.patch.set_facecolor(bg_color)
        self.ax.set_facecolor(bg_color)
        
        self.ax.spines['bottom'].set_color("#334155" if is_dark else "#cbd5e1")
        self.ax.spines['top'].set_color("none")
        self.ax.spines['right'].set_color("none")
        self.ax.spines['left'].set_color("#334155" if is_dark else "#cbd5e1")
        
        self.ax.xaxis.label.set_color(text_color)
        self.ax.yaxis.label.set_color(text_color)
        self.ax.tick_params(colors=text_color, which='both')
        self.fig.tight_layout()
