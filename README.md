# 📊 Premium BMI Calculator & Weight Tracker

A highly polished, feature-rich desktop application built with Python and **PyQt6** for calculating, tracking, and analyzing Body Mass Index (BMI). This application integrates a local SQLite database for persistent user records, interactive Matplotlib charting for weight/BMI progression visualization, and a PDF report generator using ReportLab.

---

## ✨ Features

* **Real-time BMI Telemetry:** Computes BMI instantly with precise category ratings (Underweight, Normal, Overweight, Obese) and dynamic health gauge indicators.
* **Persistent History Tracker:** Save entry logs (weight, height, age, gender) locally in a secure SQLite database.
* **Progress Visualization:** Interactive weight trend progression over time using custom-styled **Matplotlib** widgets.
* **PDF Report Dispatch:** Instantly generate and export comprehensive health summary reports as beautifully formatted PDFs, complete with tailored nutrition and exercise recommendations.
* **Advanced Visual Aesthetics:** Modern UI supporting both **Dark Mode** and **Light Mode** themes with smooth transitions, card layouts, and custom typography.
* **Unit System Flexibility:** Seamlessly switch between **Metric** (kg/cm) and **Imperial** (lbs/ft-in) unit systems with automatic real-time conversion.

---

## 📂 Code Architecture

The application is structured modularly across clean, separation-of-concern components:

* 📄 **[main.py](file:///d:/Python%20Dev/BMI_CALC_python/main.py):** Main application entry point. Coordinates the UI flow, manages state (e.g. active theme, units, profile details), routes tab screens, handles event signals, and coordinates PDF generation.
  * Key Class: [MainWindow](file:///d:/Python%20Dev/BMI_CALC_python/main.py#L19) - The primary controller.
* 📄 **[calculator.py](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py):** Core logic and mathematical formulations. Contains helper functions for weight, height, BMR, TDEE, Body Fat, and Ideal Weight range calculations.
  * Key Functions: [calculate_bmi](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py#L28), [get_bmi_category](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py#L34), [calculate_body_fat](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py#L116), [calculate_bmr](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py#L129), [calculate_tdee](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py#L142).
* 📄 **[database.py](file:///d:/Python%20Dev/BMI_CALC_python/database.py):** Data persistence layer. Handles connection pooling, SQLite initialization, adding entries, fetching logs, and clearing database records.
  * Key Functions: [initialize_db](file:///d:/Python%20Dev/BMI_CALC_python/database.py#L13), [add_log](file:///d:/Python%20Dev/BMI_CALC_python/database.py#L33), [get_all_logs](file:///d:/Python%20Dev/BMI_CALC_python/database.py#L44).
* 📄 **[widgets.py](file:///d:/Python%20Dev/BMI_CALC_python/widgets.py):** Custom reusable GUI widgets.
  * [BMIGauge](file:///d:/Python%20Dev/BMI_CALC_python/widgets.py#L18): Speedometer-style dial widget utilizing standard QPainter vector graphics.
  * [GenderCard](file:///d:/Python%20Dev/BMI_CALC_python/widgets.py#L155): Stylized selection cards for profile gender inputs.
  * [TrendChart](file:///d:/Python%20Dev/BMI_CALC_python/widgets.py#L249): Customized Matplotlib canvas embedding to display progression graphs.
* 📄 **[styles.py](file:///d:/Python%20Dev/BMI_CALC_python/styles.py):** Central styling sheets. Houses complete custom Qt Style Sheet (QSS) stylesheets for dark theme [DARK_STYLE](file:///d:/Python%20Dev/BMI_CALC_python/styles.py#L6) and light theme [LIGHT_STYLE](file:///d:/Python%20Dev/BMI_CALC_python/styles.py#L249).
* 📄 **[requirements.txt](file:///d:/Python%20Dev/BMI_CALC_python/requirements.txt):** Project dependencies.

---

## 🧮 Mathematical Formulations

To ensure medical-grade precision in calculations, the following algorithms are implemented inside [calculator.py](file:///d:/Python%20Dev/BMI_CALC_python/calculator.py):

### 1. Body Mass Index (BMI)
$$\text{BMI} = \frac{\text{Weight (kg)}}{\text{Height (m)}^2}$$

### 2. Basal Metabolic Rate (BMR) - Mifflin-St Jeor Equation
* **Men:** $\text{BMR} = 10 \times \text{Weight (kg)} + 6.25 \times \text{Height (cm)} - 5 \times \text{Age (years)} + 5$
* **Women:** $\text{BMR} = 10 \times \text{Weight (kg)} + 6.25 \times \text{Height (cm)} - 5 \times \text{Age (years)} - 161$

### 3. Total Daily Energy Expenditure (TDEE)
$$\text{TDEE} = \text{BMR} \times \text{Activity Factor}$$
* *Sedentary:* $1.2$
* *Lightly Active:* $1.375$
* *Moderately Active:* $1.55$
* *Very Active:* $1.725$
* *Extremely Active:* $1.9$

### 4. Body Fat Percentage Estimation (Deurenberg Formula)
$$\text{Body Fat \%} = 1.20 \times \text{BMI} + 0.23 \times \text{Age} - 10.8 \times \text{Gender Factor} - 5.4$$
*(where Gender Factor = $1$ for males, $0$ for females)*

---

## 🗄️ Database Schema

All user history records are stored in the local SQLite table `bmi_logs`.
The schema details are as follows:

| Column Name | SQLite Data Type | Description |
| :--- | :--- | :--- |
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` | Unique identifier for each log entry. |
| `date` | `TEXT` | Log date formatted as `YYYY-MM-DD`. |
| `weight` | `REAL` | Logged weight value (system units). |
| `height` | `REAL` | Logged height value (system units). |
| `unit_system` | `TEXT` | Active unit system (`metric` or `imperial`). |
| `bmi` | `REAL` | Calculated Body Mass Index score. |
| `category` | `TEXT` | BMI classification status category. |
| `gender` | `TEXT` | Selected profile gender (`male` or `female`). |
| `age` | `INTEGER` | User age at the time of logging. |

---

## ⚙️ Quick Start & Installation

### 1. Prerequisites
Ensure you have **Python 3.10** or higher installed on your system.

### 2. Navigate to the Directory
Open your terminal and navigate to the project directory:
```bash
cd "d:/Python Dev/BMI_CALC_python"
```

### 3. Set Up Virtual Environment (Recommended)
Create and activate a virtual environment to isolate project dependencies:
* **Windows:**
  ```powershell
  python -m venv venv
  .\venv\Scripts\activate
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Install Dependencies
Install all required third-party libraries:
```bash
pip install -r requirements.txt
```

### 5. Launch the Application
Start the interactive GUI desktop app:
```bash
python main.py
```
