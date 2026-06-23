import sys
import os
import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QDoubleSpinBox, QSpinBox, QSlider, QComboBox, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QFileDialog,
    QFrame, QDateEdit
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QIcon, QFont, QColor

# Import custom modules
import calculator
import database
import styles
from widgets import BMIGauge, GenderCard, TrendChart

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Oasis BMI Health Tracker & Analyzer")
        self.setMinimumSize(950, 650)
        
        # State Variables
        self.is_dark_mode = True
        self.current_gender = "male"
        self.current_unit_system = "metric"
        
        # Initialize Database
        database.initialize_db()
        
        # Initialize UI Components
        self.setup_ui()
        
        # Set Style
        self.apply_theme()
        
        # Perform Initial Calculation
        self.recalculate()
        self.load_history_data()

    def setup_ui(self):
        # Central widget and base layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(10)
        
        # Header Layout
        header_layout = QHBoxLayout()
        self.title_label = QLabel("OASIS HEALTH METRICS")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setStyleSheet("font-size: 24px; font-weight: 800; letter-spacing: 1px;")
        
        self.subtitle_label = QLabel("Professional BMI & Body Analysis Tracker")
        self.subtitle_label.setStyleSheet("color: #6366f1; font-weight: bold; font-size: 11px;")
        
        title_vbox = QVBoxLayout()
        title_vbox.addWidget(self.title_label)
        title_vbox.addWidget(self.subtitle_label)
        title_vbox.setSpacing(2)
        
        header_layout.addLayout(title_vbox)
        header_layout.addStretch()
        
        self.theme_btn = QPushButton("☀️ Light Mode")
        self.theme_btn.setObjectName("secondaryButton")
        self.theme_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.theme_btn.clicked.connect(self.toggle_theme)
        header_layout.addWidget(self.theme_btn)
        
        main_layout.addLayout(header_layout)
        
        # Main Tab Widget
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Build Tabs
        self.build_calculator_tab()
        self.build_history_tab()

    def build_calculator_tab(self):
        calc_widget = QWidget()
        calc_layout = QHBoxLayout(calc_widget)
        calc_layout.setContentsMargins(15, 15, 15, 15)
        calc_layout.setSpacing(20)
        
        # Left Panel (Inputs)
        left_panel = QFrame()
        left_panel.setObjectName("cardFrame")
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(15)
        
        # 1. Gender Selection
        gender_title = QLabel("Select Gender")
        gender_title.setStyleSheet("font-weight: bold; font-size: 14px; color: #6366f1;")
        left_layout.addWidget(gender_title)
        
        gender_hbox = QHBoxLayout()
        self.male_card = GenderCard("male", "MALE", "♂️", self)
        self.female_card = GenderCard("female", "FEMALE", "♀️", self)
        
        self.male_card.set_selected(True)
        self.male_card.clicked.connect(self.set_gender)
        self.female_card.clicked.connect(self.set_gender)
        
        gender_hbox.addWidget(self.male_card)
        gender_hbox.addWidget(self.female_card)
        left_layout.addLayout(gender_hbox)
        
        # 2. Age Selection
        age_hbox = QHBoxLayout()
        age_label = QLabel("Age (Years):")
        age_label.setStyleSheet("font-weight: bold;")
        self.age_spin = QSpinBox()
        self.age_spin.setRange(1, 120)
        self.age_spin.setValue(25)
        self.age_spin.setFixedWidth(80)
        self.age_spin.valueChanged.connect(self.recalculate)
        
        age_hbox.addWidget(age_label)
        age_hbox.addWidget(self.age_spin)
        age_hbox.addStretch()
        left_layout.addLayout(age_hbox)
        
        # 3. Unit Selector
        unit_hbox = QHBoxLayout()
        unit_label = QLabel("Measurement Unit:")
        unit_label.setStyleSheet("font-weight: bold;")
        self.unit_combo = QComboBox()
        self.unit_combo.addItems(["Metric (kg / cm)", "Imperial (lbs / ft-in)"])
        self.unit_combo.currentIndexChanged.connect(self.on_unit_system_changed)
        self.unit_combo.setFixedWidth(180)
        
        unit_hbox.addWidget(unit_label)
        unit_hbox.addWidget(self.unit_combo)
        unit_hbox.addStretch()
        left_layout.addLayout(unit_hbox)
        
        # 4. Weight Container
        self.weight_label = QLabel("Weight (kg):")
        self.weight_label.setStyleSheet("font-weight: bold;")
        left_layout.addWidget(self.weight_label)
        
        weight_input_hbox = QHBoxLayout()
        self.weight_spin = QDoubleSpinBox()
        self.weight_spin.setDecimals(1)
        self.weight_spin.setFixedWidth(100)
        self.weight_spin.valueChanged.connect(self.on_weight_spin_changed)
        
        # Slider setup (scaled by 10 to simulate decimals)
        self.weight_slider = QSlider(Qt.Orientation.Horizontal)
        self.weight_slider.valueChanged.connect(self.on_weight_slider_changed)
        
        weight_input_hbox.addWidget(self.weight_spin)
        weight_input_hbox.addWidget(self.weight_slider)
        left_layout.addLayout(weight_input_hbox)
        
        # 5. Height Container
        self.height_label = QLabel("Height (cm):")
        self.height_label.setStyleSheet("font-weight: bold;")
        left_layout.addWidget(self.height_label)
        
        # Heights: Metric Widget & Slider
        self.height_metric_container = QWidget()
        height_metric_layout = QHBoxLayout(self.height_metric_container)
        height_metric_layout.setContentsMargins(0, 0, 0, 0)
        
        self.height_spin = QDoubleSpinBox()
        self.height_spin.setDecimals(1)
        self.height_spin.setFixedWidth(100)
        self.height_spin.valueChanged.connect(self.on_height_spin_changed)
        
        self.height_slider = QSlider(Qt.Orientation.Horizontal)
        self.height_slider.valueChanged.connect(self.on_height_slider_changed)
        
        height_metric_layout.addWidget(self.height_spin)
        height_metric_layout.addWidget(self.height_slider)
        left_layout.addWidget(self.height_metric_container)
        
        # Heights: Imperial Widgets (Feet/Inches)
        self.height_imperial_container = QWidget()
        height_imp_layout = QHBoxLayout(self.height_imperial_container)
        height_imp_layout.setContentsMargins(0, 0, 0, 0)
        
        self.height_ft_spin = QSpinBox()
        self.height_ft_spin.setRange(1, 8)
        self.height_ft_spin.setValue(5)
        self.height_ft_spin.valueChanged.connect(self.on_height_imperial_fields_changed)
        
        ft_label = QLabel("ft")
        ft_label.setStyleSheet("margin-right: 10px;")
        
        self.height_in_spin = QDoubleSpinBox()
        self.height_in_spin.setDecimals(1)
        self.height_in_spin.setRange(0.0, 11.9)
        self.height_in_spin.setValue(7.0)
        self.height_in_spin.valueChanged.connect(self.on_height_imperial_fields_changed)
        
        in_label = QLabel("in")
        
        self.height_imperial_slider = QSlider(Qt.Orientation.Horizontal)
        self.height_imperial_slider.valueChanged.connect(self.on_height_imperial_slider_changed)
        
        height_imp_layout.addWidget(self.height_ft_spin)
        height_imp_layout.addWidget(ft_label)
        height_imp_layout.addWidget(self.height_in_spin)
        height_imp_layout.addWidget(in_label)
        height_imp_layout.addWidget(self.height_imperial_slider)
        
        left_layout.addWidget(self.height_imperial_container)
        self.height_imperial_container.hide() # Initially hidden
        
        # 6. Activity Level Selector (for BMR/TDEE calculations)
        activity_label = QLabel("Physical Activity Level:")
        activity_label.setStyleSheet("font-weight: bold;")
        self.activity_combo = QComboBox()
        self.activity_combo.addItems([
            "Sedentary (Little to no exercise)",
            "Lightly Active (Light exercise 1-3 days/week)",
            "Moderately Active (Moderate exercise 3-5 days/week)",
            "Very Active (Hard exercise 6-7 days/week)",
            "Extremely Active (Physical job / Hard daily training)"
        ])
        self.activity_combo.currentIndexChanged.connect(self.recalculate)
        left_layout.addWidget(activity_label)
        left_layout.addWidget(self.activity_combo)
        
        # 7. Record Saving & Date selection
        save_hbox = QHBoxLayout()
        self.record_date_edit = QDateEdit(QDate.currentDate())
        self.record_date_edit.setCalendarPopup(True)
        self.record_date_edit.setFixedWidth(110)
        
        self.save_btn = QPushButton("Save Log Entry")
        self.save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.save_btn.clicked.connect(self.save_current_log)
        
        save_hbox.addWidget(self.record_date_edit)
        save_hbox.addWidget(self.save_btn)
        left_layout.addLayout(save_hbox)
        
        # Left Panel Constraints & Setup
        left_panel.setFixedWidth(400)
        calc_layout.addWidget(left_panel)
        
        # Right Panel (Visual Results)
        right_panel = QFrame()
        right_panel.setObjectName("cardFrame")
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(15)
        
        # Custom Speedometer Gauge
        self.gauge = BMIGauge()
        right_layout.addWidget(self.gauge, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Numeric Stats Grid
        stats_frame = QFrame()
        stats_frame.setStyleSheet("background-color: rgba(15, 23, 42, 0.3); border-radius: 8px; padding: 10px;")
        stats_layout = QVBoxLayout(stats_frame)
        stats_layout.setSpacing(8)
        
        # BMI Classification Category
        category_hbox = QHBoxLayout()
        cat_label = QLabel("Status:")
        cat_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.result_cat = QLabel("Normal")
        self.result_cat.setObjectName("categoryLabel")
        self.result_cat.setStyleSheet("font-weight: 800; font-size: 16px;")
        category_hbox.addWidget(cat_label)
        category_hbox.addWidget(self.result_cat)
        category_hbox.addStretch()
        stats_layout.addLayout(category_hbox)
        
        # Metrics labels
        self.ideal_weight_lbl = QLabel("Ideal Weight Range: --")
        self.body_fat_lbl = QLabel("Estimated Body Fat: --")
        self.bmr_lbl = QLabel("BMR (Basal Metabolism): --")
        self.tdee_lbl = QLabel("TDEE (Daily Energy Burn): --")
        
        metric_labels = [self.ideal_weight_lbl, self.body_fat_lbl, self.bmr_lbl, self.tdee_lbl]
        for lbl in metric_labels:
            lbl.setStyleSheet("font-size: 13px; font-weight: 500;")
            stats_layout.addWidget(lbl)
            
        right_layout.addWidget(stats_frame)
        
        # Recommendations Card
        rec_title = QLabel("Personalized Health Guidance:")
        rec_title.setStyleSheet("font-weight: bold; font-size: 13px; color: #6366f1;")
        self.rec_text = QLabel()
        self.rec_text.setWordWrap(True)
        self.rec_text.setStyleSheet("line-height: 1.4; color: #94a3b8; font-size: 12px;")
        
        right_layout.addWidget(rec_title)
        right_layout.addWidget(self.rec_text)
        right_layout.addStretch()
        
        calc_layout.addWidget(right_panel)
        self.tabs.addTab(calc_widget, "BMI Calculator")
        
        # Initialize slider bounds based on Metric default
        self.configure_ranges()

    def build_history_tab(self):
        history_widget = QWidget()
        history_layout = QHBoxLayout(history_widget)
        history_layout.setContentsMargins(15, 15, 15, 15)
        history_layout.setSpacing(20)
        
        # Left side: Logs database table view
        table_frame = QFrame()
        table_frame.setObjectName("cardFrame")
        table_layout = QVBoxLayout(table_frame)
        table_layout.setSpacing(10)
        
        table_title = QLabel("Historical Measurements Log")
        table_title.setStyleSheet("font-weight: bold; font-size: 16px; color: #6366f1;")
        table_layout.addWidget(table_title)
        
        self.logs_table = QTableWidget()
        self.logs_table.setColumnCount(8)
        self.logs_table.setHorizontalHeaderLabels([
            "ID", "Date", "Weight", "Height", "Unit", "BMI Score", "Category", "Profile"
        ])
        self.logs_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.logs_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents) # ID
        self.logs_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.logs_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        table_layout.addWidget(self.logs_table)
        
        # Table action control buttons
        btn_layout = QHBoxLayout()
        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.setObjectName("secondaryButton")
        self.delete_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.delete_btn.clicked.connect(self.delete_selected_log)
        
        self.clear_btn = QPushButton("Clear All Logs")
        self.clear_btn.setObjectName("secondaryButton")
        self.clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_btn.clicked.connect(self.clear_history)
        
        self.pdf_btn = QPushButton("Export PDF Assessment")
        self.pdf_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.pdf_btn.clicked.connect(self.export_pdf_report)
        
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(self.pdf_btn)
        table_layout.addLayout(btn_layout)
        
        history_layout.addWidget(table_frame, 3) # Give 3 parts of space
        
        # Right side: Weight tracking trend analytics graph
        chart_frame = QFrame()
        chart_frame.setObjectName("cardFrame")
        chart_layout = QVBoxLayout(chart_frame)
        chart_layout.setSpacing(10)
        
        chart_title = QLabel("Weight Progression Progress")
        chart_title.setStyleSheet("font-weight: bold; font-size: 16px; color: #6366f1;")
        chart_layout.addWidget(chart_title)
        
        self.chart = TrendChart(self)
        chart_layout.addWidget(self.chart)
        
        history_layout.addWidget(chart_frame, 2) # Give 2 parts of space
        
        self.tabs.addTab(history_widget, "History & Progression Trends")

    def configure_ranges(self):
        """Sets correct slider/spinbox limits and defaults based on the unit system."""
        if self.current_unit_system == "metric":
            self.weight_label.setText("Weight (kg):")
            self.height_label.setText("Height (cm):")
            
            # Weight: 10 kg to 250 kg
            self.weight_spin.setRange(10.0, 250.0)
            self.weight_spin.setValue(70.0)
            self.weight_slider.setRange(100, 2500)
            self.weight_slider.setValue(700)
            
            # Height: 50 cm to 250 cm
            self.height_spin.setRange(50.0, 250.0)
            self.height_spin.setValue(170.0)
            self.height_slider.setRange(500, 2500)
            self.height_slider.setValue(1700)
            
            # Toggle widget states
            self.height_metric_container.show()
            self.height_imperial_container.hide()
        else:
            self.weight_label.setText("Weight (lbs):")
            self.height_label.setText("Height (feet / inches):")
            
            # Weight: 22 lbs to 550 lbs
            self.weight_spin.setRange(22.0, 550.0)
            self.weight_spin.setValue(154.0)
            self.weight_slider.setRange(220, 5500)
            self.weight_slider.setValue(1540)
            
            # Height Feet: 1 to 8 ft, Inches: 0 to 11.9 in
            # Imperial Slider height mapping: 20 inches to 100 inches
            self.height_imperial_slider.setRange(200, 1000)
            
            # Sync feet/inch widgets to 5 ft 7 inches default
            self.height_ft_spin.setValue(5)
            self.height_in_spin.setValue(7.0)
            
            # Sync slider
            total_inches = (5 * 12) + 7.0
            self.height_imperial_slider.setValue(int(total_inches * 10))
            
            # Toggle widget states
            self.height_metric_container.hide()
            self.height_imperial_container.show()

    # Event Handlers: Theme Switch
    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.apply_theme()
        
    def apply_theme(self):
        if self.is_dark_mode:
            self.setStyleSheet(styles.DARK_STYLE)
            self.theme_btn.setText("☀️ Light Mode")
        else:
            self.setStyleSheet(styles.LIGHT_STYLE)
            self.theme_btn.setText("🌙 Dark Mode")
            
        # Notify Custom Widgets to Redraw with appropriate styling colors
        self.gauge.set_theme(self.is_dark_mode)
        self.male_card.set_theme(self.is_dark_mode)
        self.female_card.set_theme(self.is_dark_mode)
        
        # Redraw chart with updated colors
        logs = database.get_all_logs()
        self.chart.update_chart(logs, self.is_dark_mode)

    # Event Handlers: Gender Select
    def set_gender(self, gender: str):
        self.current_gender = gender
        if gender == "male":
            self.male_card.set_selected(True)
            self.female_card.set_selected(False)
        else:
            self.male_card.set_selected(False)
            self.female_card.set_selected(True)
        self.recalculate()

    # Event Handlers: Units Toggle
    def on_unit_system_changed(self, index: int):
        prev_system = self.current_unit_system
        self.current_unit_system = "metric" if index == 0 else "imperial"
        
        # Read old metrics
        old_w = self.weight_spin.value()
        
        if prev_system == "metric" and self.current_unit_system == "imperial":
            # Convert metric to imperial values
            new_w = calculator.kg_to_lbs(old_w)
            old_h = self.height_spin.value()
            new_h_ft, new_h_in = calculator.cm_to_feet_inches(old_h)
            
            self.configure_ranges()
            
            # Block recalculation signals during sync to avoid duplicate updates
            self.weight_spin.blockSignals(True)
            self.weight_spin.setValue(round(new_w, 1))
            self.weight_slider.setValue(int(new_w * 10))
            self.weight_spin.blockSignals(False)
            
            self.height_ft_spin.blockSignals(True)
            self.height_in_spin.blockSignals(True)
            self.height_ft_spin.setValue(new_h_ft)
            self.height_in_spin.setValue(new_h_in)
            self.height_imperial_slider.setValue(int(((new_h_ft * 12) + new_h_in) * 10))
            self.height_ft_spin.blockSignals(False)
            self.height_in_spin.blockSignals(False)
            
        elif prev_system == "imperial" and self.current_unit_system == "metric":
            # Convert imperial to metric values
            new_w = calculator.lbs_to_kg(old_w)
            ft = self.height_ft_spin.value()
            inches = self.height_in_spin.value()
            new_h = calculator.feet_inches_to_cm(ft, inches)
            
            self.configure_ranges()
            
            self.weight_spin.blockSignals(True)
            self.weight_spin.setValue(round(new_w, 1))
            self.weight_slider.setValue(int(new_w * 10))
            self.weight_spin.blockSignals(False)
            
            self.height_spin.blockSignals(True)
            self.height_spin.setValue(round(new_h, 1))
            self.height_slider.setValue(int(new_h * 10))
            self.height_spin.blockSignals(False)
            
        self.recalculate()

    # Event Handlers: Sliders & Spinbox Synchronization
    def on_weight_spin_changed(self, val: float):
        self.weight_slider.blockSignals(True)
        self.weight_slider.setValue(int(val * 10))
        self.weight_slider.blockSignals(False)
        self.recalculate()

    def on_weight_slider_changed(self, val: int):
        self.weight_spin.blockSignals(True)
        self.weight_spin.setValue(val / 10.0)
        self.weight_spin.blockSignals(False)
        self.recalculate()

    def on_height_spin_changed(self, val: float):
        self.height_slider.blockSignals(True)
        self.height_slider.setValue(int(val * 10))
        self.height_slider.blockSignals(False)
        self.recalculate()

    def on_height_slider_changed(self, val: int):
        self.height_spin.blockSignals(True)
        self.height_spin.setValue(val / 10.0)
        self.height_spin.blockSignals(False)
        self.recalculate()

    def on_height_imperial_fields_changed(self):
        ft = self.height_ft_spin.value()
        inches = self.height_in_spin.value()
        total_in = (ft * 12) + inches
        self.height_imperial_slider.blockSignals(True)
        self.height_imperial_slider.setValue(int(total_in * 10))
        self.height_imperial_slider.blockSignals(False)
        self.recalculate()

    def on_height_imperial_slider_changed(self, val: int):
        total_in = val / 10.0
        ft = int(total_in // 12)
        inches = total_in % 12
        self.height_ft_spin.blockSignals(True)
        self.height_in_spin.blockSignals(True)
        self.height_ft_spin.setValue(ft)
        self.height_in_spin.setValue(round(inches, 1))
        self.height_ft_spin.blockSignals(False)
        self.height_in_spin.blockSignals(False)
        self.recalculate()

    # Dynamic Math & Calculations Manager
    def recalculate(self):
        # Extract age
        age = self.age_spin.value()
        
        # Resolve weight in kg & height in cm
        if self.current_unit_system == "metric":
            weight_kg = self.weight_spin.value()
            height_cm = self.height_spin.value()
        else:
            weight_lbs = self.weight_spin.value()
            weight_kg = calculator.lbs_to_kg(weight_lbs)
            
            ft = self.height_ft_spin.value()
            inches = self.height_in_spin.value()
            height_cm = calculator.feet_inches_to_cm(ft, inches)
            
        # Core Calculations
        bmi = calculator.calculate_bmi(weight_kg, height_cm)
        cat_info = calculator.get_bmi_category(bmi)
        ideal_min_kg, ideal_max_kg = calculator.calculate_ideal_weight(height_cm)
        body_fat = calculator.calculate_body_fat(bmi, age, self.current_gender)
        bmr = calculator.calculate_bmr(weight_kg, height_cm, age, self.current_gender)
        
        # Activity Factor Index Lookup
        activity_keys = ["sedentary", "light", "moderate", "active", "extreme"]
        current_act_key = activity_keys[self.activity_combo.currentIndex()]
        tdee = calculator.calculate_tdee(bmr, current_act_key)
        
        # Update UI Outputs: Gauge Widget
        self.gauge.set_bmi(bmi)
        
        # Status Label text & color
        self.result_cat.setText(cat_info["name"].upper())
        self.result_cat.setStyleSheet(f"color: {cat_info['color']}; font-weight: 800; font-size: 16px;")
        
        # Ideal Weight ranges based on active units
        if self.current_unit_system == "metric":
            self.ideal_weight_lbl.setText(f"Ideal Weight Range:  {ideal_min_kg:.1f} - {ideal_max_kg:.1f} kg")
        else:
            ideal_min_lbs = calculator.kg_to_lbs(ideal_min_kg)
            ideal_max_lbs = calculator.kg_to_lbs(ideal_max_kg)
            self.ideal_weight_lbl.setText(f"Ideal Weight Range:  {ideal_min_lbs:.1f} - {ideal_max_lbs:.1f} lbs")
            
        # Custom parameters updates
        self.body_fat_lbl.setText(f"Estimated Body Fat:  {body_fat:.1f}%")
        self.bmr_lbl.setText(f"BMR (Basal Metabolism):  {int(bmr):,} kcal / day")
        self.tdee_lbl.setText(f"TDEE (Daily Energy Burn):  {int(tdee):,} kcal / day")
        
        # Dynamic Recommendations Text Bullet points formatting
        rec_html = "<ul style='margin-top: 0px; margin-bottom: 0px;'>"
        for tip in cat_info["advice"]:
            rec_html += f"<li style='margin-bottom: 4px;'>{tip}</li>"
        rec_html += "</ul>"
        self.rec_text.setText(rec_html)

    # Database: Loading logs table
    def load_history_data(self):
        logs = database.get_all_logs()
        self.logs_table.setRowCount(len(logs))
        
        for row_idx, log in enumerate(logs):
            # Formulate entries
            # Display units conversion label based on measurement records
            if log["unit_system"] == "metric":
                weight_str = f"{log['weight']:.1f} kg"
                height_str = f"{log['height']:.1f} cm"
            else:
                weight_str = f"{log['weight']:.1f} lbs"
                ft, inches = calculator.cm_to_feet_inches(log["height"]) if log["unit_system"] == "metric" else (int(log["height"] // 12), log["height"] % 12)
                # Keep database records metrics clear
                # DB stores metrics matching current input state at save
                height_str = f"{int(log['height'])} in" if log["unit_system"] == "imperial" else f"{log['height']:.1f} cm"
                
            profile_str = f"{log['gender'].capitalize()}, {log['age']}y"
            
            # Build Widget Items
            self.logs_table.setItem(row_idx, 0, QTableWidgetItem(str(log["id"])))
            self.logs_table.setItem(row_idx, 1, QTableWidgetItem(log["date"]))
            self.logs_table.setItem(row_idx, 2, QTableWidgetItem(weight_str))
            self.logs_table.setItem(row_idx, 3, QTableWidgetItem(height_str))
            self.logs_table.setItem(row_idx, 4, QTableWidgetItem(log["unit_system"].capitalize()))
            
            bmi_item = QTableWidgetItem(f"{log['bmi']:.1f}")
            bmi_item.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
            self.logs_table.setItem(row_idx, 5, bmi_item)
            
            cat_item = QTableWidgetItem(log["category"])
            cat_color = calculator.get_bmi_category(log["bmi"])["color"]
            cat_item.setForeground(QColor(cat_color))
            cat_item.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
            self.logs_table.setItem(row_idx, 6, cat_item)
            
            self.logs_table.setItem(row_idx, 7, QTableWidgetItem(profile_str))
            
        # Draw matplotlib trend chart
        self.chart.update_chart(logs, self.is_dark_mode)

    # Database: Save New Entry
    def save_current_log(self):
        date_str = self.record_date_edit.date().toString("yyyy-MM-dd")
        age = self.age_spin.value()
        gender = self.current_gender
        
        if self.current_unit_system == "metric":
            weight = self.weight_spin.value()
            height = self.height_spin.value()
            weight_kg = weight
            height_cm = height
        else:
            weight = self.weight_spin.value()
            # If imperial weight is saved, we save imperial raw values
            weight_kg = calculator.lbs_to_kg(weight)
            
            ft = self.height_ft_spin.value()
            inches = self.height_in_spin.value()
            height_cm = calculator.feet_inches_to_cm(ft, inches)
            # Store height in inches in database when imperial selected
            height = (ft * 12) + inches
            
        bmi = calculator.calculate_bmi(weight_kg, height_cm)
        category = calculator.get_bmi_category(bmi)["name"]
        
        database.add_log(
            date_str=date_str,
            weight=weight,
            height=height,
            unit_system=self.current_unit_system,
            bmi=bmi,
            category=category,
            gender=gender,
            age=age
        )
        
        # Load back updated logs and redraw elements
        self.load_history_data()
        QMessageBox.information(self, "Success", "Measurement record saved to logs history!")

    # Database: Delete row log
    def delete_selected_log(self):
        selected_ranges = self.logs_table.selectedRanges()
        if not selected_ranges:
            QMessageBox.warning(self, "Selection Required", "Please select a row from the logs table to delete.")
            return
            
        selected_row = selected_ranges[0].topRow()
        log_id = int(self.logs_table.item(selected_row, 0).text())
        
        confirm = QMessageBox.question(
            self, "Confirm Deletion",
            "Are you sure you want to delete the selected measurement record?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if confirm == QMessageBox.StandardButton.Yes:
            database.delete_log(log_id)
            self.load_history_data()

    # Database: Reset history logs
    def clear_history(self):
        confirm = QMessageBox.question(
            self, "Confirm Clearing Data",
            "Are you sure you want to delete ALL records from your history tracker? This cannot be undone.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if confirm == QMessageBox.StandardButton.Yes:
            database.clear_all_logs()
            self.load_history_data()

    # PDF Assessment Exporter using ReportLab
    def export_pdf_report(self):
        logs = database.get_all_logs()
        if not logs:
            QMessageBox.warning(self, "No Logs Found", "There are no records logged in your history to export. Please log weight entries first.")
            return
            
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Health Report Card", "Oasis_BMI_Health_Report.pdf", "PDF Documents (*.pdf)"
        )
        
        if not file_path:
            return
            
        try:
            # Build PDF Document template
            from reportlab.lib.pagesizes import letter
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib import colors
            
            doc = SimpleDocTemplate(file_path, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
            story = []
            
            # Custom stylesheet settings
            styles_list = getSampleStyleSheet()
            
            title_style = ParagraphStyle(
                'ReportTitle',
                parent=styles_list['Heading1'],
                fontSize=24,
                textColor=colors.HexColor("#4f46e5"), # Indigo accent color
                spaceAfter=15,
                alignment=1 # Center
            )
            
            h2_style = ParagraphStyle(
                'SectionHeader',
                parent=styles_list['Heading2'],
                fontSize=14,
                textColor=colors.HexColor("#1e293b"),
                spaceBefore=12,
                spaceAfter=8
            )
            
            body_style = ParagraphStyle(
                'BodyTextCustom',
                parent=styles_list['BodyText'],
                fontSize=10,
                textColor=colors.HexColor("#334155"),
                spaceAfter=5
            )
            
            bold_label_style = ParagraphStyle(
                'BoldLabel',
                parent=body_style,
                fontName='Helvetica-Bold'
            )
            
            # Header Block
            story.append(Paragraph("OASIS BMI & HEALTH PROFILE ASSESSMENT", title_style))
            story.append(Paragraph(f"<b>Generated on:</b> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}", body_style))
            story.append(Spacer(1, 15))
            
            # Fetch Latest log as representative patient data
            latest_log = logs[-1]
            
            # Construct User Profile Info Cards Table
            story.append(Paragraph("Current Health Profile Summary (Latest Log)", h2_style))
            
            # BMI assessment & status values
            bmi_score = latest_log["bmi"]
            cat_desc = calculator.get_bmi_category(bmi_score)
            
            # Standardize output weights and heights based on record save metrics
            if latest_log["unit_system"] == "metric":
                weight_val = f"{latest_log['weight']:.1f} kg"
                height_val = f"{latest_log['height']:.1f} cm"
            else:
                weight_val = f"{latest_log['weight']:.1f} lbs"
                # If metric database check
                height_val = f"{latest_log['height']:.1f} in"
                
            ideal_min_kg, ideal_max_kg = calculator.calculate_ideal_weight(
                latest_log["height"] if latest_log["unit_system"] == "metric" 
                else calculator.inches_to_cm(latest_log["height"])
            )
            
            if latest_log["unit_system"] == "metric":
                ideal_str = f"{ideal_min_kg:.1f} - {ideal_max_kg:.1f} kg"
            else:
                ideal_str = f"{calculator.kg_to_lbs(ideal_min_kg):.1f} - {calculator.kg_to_lbs(ideal_max_kg):.1f} lbs"
                
            body_fat_val = calculator.calculate_body_fat(bmi_score, latest_log["age"], latest_log["gender"])
            bmr_val = calculator.calculate_bmr(
                latest_log["weight"] if latest_log["unit_system"] == "metric" else calculator.lbs_to_kg(latest_log["weight"]),
                latest_log["height"] if latest_log["unit_system"] == "metric" else calculator.inches_to_cm(latest_log["height"]),
                latest_log["age"], latest_log["gender"]
            )
            
            profile_data = [
                [Paragraph("<b>Parameter</b>", bold_label_style), Paragraph("<b>Logged Value</b>", bold_label_style), Paragraph("<b>Parameter</b>", bold_label_style), Paragraph("<b>Logged Value</b>", bold_label_style)],
                [Paragraph("Gender Profile:", body_style), Paragraph(latest_log["gender"].upper(), body_style), Paragraph("Current Weight:", body_style), Paragraph(weight_val, body_style)],
                [Paragraph("Recorded Age:", body_style), Paragraph(f"{latest_log['age']} Years", body_style), Paragraph("Recorded Height:", body_style), Paragraph(height_val, body_style)],
                [Paragraph("Calculated BMI:", bold_label_style), Paragraph(f"<b>{bmi_score:.1f}</b>", bold_label_style), Paragraph("Body Fat % Est:", body_style), Paragraph(f"{body_fat_val:.1f}%", body_style)],
                [Paragraph("BMI Category Classification:", bold_label_style), Paragraph(f"<font color='{cat_desc['color']}'><b>{latest_log['category'].upper()}</b></font>", body_style), Paragraph("Ideal Weight Range:", body_style), Paragraph(ideal_str, body_style)],
                [Paragraph("Basal Metabolic Rate:", body_style), Paragraph(f"{int(bmr_val):,} kcal / day", body_style), Paragraph("TDEE (Daily Activity BMR):", body_style), Paragraph(f"Calculated from activity", body_style)]
            ]
            
            profile_table = Table(profile_data, colWidths=[130, 130, 130, 130])
            profile_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e0e7ff")),
                ('TEXTCOLOR', (0,0), (-1,0), colors.HexColor("#1e293b")),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,0), 6),
                ('TOPPADDING', (0,0), (-1,0), 6),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
                ('LINEBELOW', (0,-1), (-1,-1), 1.5, colors.HexColor("#6366f1")),
            ]))
            story.append(profile_table)
            story.append(Spacer(1, 15))
            
            # Health Advice Guidelines Paragraphs
            story.append(Paragraph("Personalized Medical & Fitness Recommendations", h2_style))
            advice_html = "Based on your latest recorded health assessment metrics:<br/><br/>"
            for index, advice_bullet in enumerate(cat_desc["advice"]):
                advice_html += f"<b>{index+1}.</b> {advice_bullet}<br/>"
            story.append(Paragraph(advice_html, body_style))
            story.append(Spacer(1, 15))
            
            # Historic Measurements logs list
            story.append(Paragraph("Logged Progress History", h2_style))
            
            # Build tables header rows
            logs_headers = [Paragraph(f"<b>{h}</b>", bold_label_style) for h in ["Date", "Weight", "Height", "Unit Mode", "BMI Score", "Category"]]
            logs_table_data = [logs_headers]
            
            # Render database history rows
            for log_item in logs:
                if log_item["unit_system"] == "metric":
                    w_str = f"{log_item['weight']:.1f} kg"
                    h_str = f"{log_item['height']:.1f} cm"
                else:
                    w_str = f"{log_item['weight']:.1f} lbs"
                    h_str = f"{log_item['height']:.1f} in"
                    
                logs_table_data.append([
                    Paragraph(log_item["date"], body_style),
                    Paragraph(w_str, body_style),
                    Paragraph(h_str, body_style),
                    Paragraph(log_item["unit_system"].capitalize(), body_style),
                    Paragraph(f"<b>{log_item['bmi']:.1f}</b>", body_style),
                    Paragraph(f"<font color='{calculator.get_bmi_category(log_item['bmi'])['color']}'>{log_item['category']}</font>", body_style)
                ])
                
            logs_table = Table(logs_table_data, colWidths=[90, 80, 80, 80, 80, 110])
            logs_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
                ('BOTTOMPADDING', (0,0), (-1,-1), 5),
                ('TOPPADDING', (0,0), (-1,-1), 5),
            ]))
            story.append(logs_table)
            
            # Build PDF
            doc.build(story)
            QMessageBox.information(self, "PDF Report Generated", f"Health report successfully saved to:\n{file_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to generate PDF Report.\nError details: {str(e)}")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
