# 📋 System Log Analyzer & Report Generator

**Python Developer Internship Program**  
Hasnain Karimain Educational Academy — Software House & Training Center

---

## 📌 Project Overview

A CLI + GUI based System Log Analyzer built in Python that loads, analyzes, searches, filters, and generates reports from system log files. Simulates real-world debugging and monitoring systems.

---

## ✅ Features

### Core Features
- Load log files (.txt / .log format)
- Analyze ERROR, WARNING, INFO messages
- Count occurrences of each log level
- Extract timestamps from logs
- Search logs by keyword
- Filter by date or log level
- Generate summary report
- Save report to TXT and CSV

### Advanced Features
- Regex-based log parsing
- Error handling (file not found, empty file)
- Modular functions (10 separate modules)
- Case-insensitive search
- Efficient processing for large files

### Bonus Features
- 📊 Visual charts using matplotlib (Bar + Pie)
- 📄 Export report to PDF
- 👁️ Real-time log monitoring
- 🔴 Highlight critical errors
- 🖥️ GUI version using Tkinter

---

## 🚀 How to Run

### Requirements
```bash
pip install matplotlib
```

### Run Program
```bash
python log_analyzer.py
```

### CLI Menu Options
```
1.  Load Log File
2.  Analyze Logs
3.  Search Logs
4.  Filter Logs
5.  Generate Report
6.  Save Report (TXT)
7.  Save Report (CSV)
8.  Show Visual Chart
9.  Export PDF Report
10. Real-Time Monitor
11. Launch GUI
12. Exit
```

---

## 📁 Project Structure

```
System Log Analyzer/
│
├── log_analyzer.py     ← Main Python file (CLI + GUI)
├── sample.log          ← Sample log file for testing
├── log_report.txt      ← Auto-generated TXT report
├── log_report.csv      ← Auto-generated CSV report
├── log_report.pdf      ← Auto-generated PDF report
└── README.md           ← This file
```

---

## 🧠 Code Modules

| Module | Functions | Description |
|--------|-----------|-------------|
| 1 | `load_log_file()` | Load .txt/.log files |
| 2 | `parse_logs()` | Regex-based parsing |
| 3 | `analyze_logs()` | Count log levels |
| 4 | `search_logs()` / `filter_by_level()` / `filter_by_date()` | Search & Filter |
| 5 | `generate_report()` / `save_report_txt()` / `save_report_csv()` | Report generation |
| 6 | `show_chart()` | Matplotlib charts |
| 7 | `export_pdf()` | PDF export |
| 8 | `monitor_log()` | Real-time monitoring |
| 9 | `cli_menu()` | CLI interface |
| 10 | `launch_gui()` | Tkinter GUI |

---

## 📊 Sample Log Format

```
2024-01-15 08:00:01 INFO : Application started successfully
2024-01-15 08:03:10 ERROR : Database connection failed
2024-01-15 08:02:45 WARNING : High memory usage detected
```

---

## 🎥 Demo Video

[Click here to watch Demo Video](https://drive.google.com/file/d/1cHj4sA-qQCuqgSCLDFQi_SrK_nX65q2r/view?usp=sharing)

---

*Built with ❤️ using Python — Requires matplotlib*
