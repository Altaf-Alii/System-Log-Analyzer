"""
╔══════════════════════════════════════════════════════════╗
║       SYSTEM LOG ANALYZER & REPORT GENERATOR            ║
║       Python Developer Internship Program                ║
║       Hasnain Karimain Educational Academy               ║
╚══════════════════════════════════════════════════════════╝

Features:
  - Load log files (TXT/LOG format)
  - Analyze ERROR, WARNING, INFO messages using Regex
  - Count occurrences of each log level
  - Extract timestamps from logs
  - Search logs by keyword (case-insensitive)
  - Filter logs by date or log level
  - Generate summary report (TXT/CSV)
  - Visual charts using matplotlib
  - Export report to PDF
  - Real-time log monitoring
  - Highlight critical errors
  - GUI version using Tkinter
  - Modular functions & error handling
"""

import os
import re
import csv
import time
import datetime
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox, ttk
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ─────────────────────────────────────────────
#  CONSTANTS
# ─────────────────────────────────────────────
LOG_LEVELS   = ["ERROR", "WARNING", "INFO"]
REPORT_FILE  = "log_report.txt"
CSV_FILE     = "log_report.csv"

# Regex pattern to parse log lines
LOG_PATTERN  = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})?\s*"
    r"(?P<level>ERROR|WARNING|INFO)\s*:?\s*(?P<message>.+)",
    re.IGNORECASE
)


# ══════════════════════════════════════════════
#  MODULE 1 — FILE LOADING
# ══════════════════════════════════════════════

def load_log_file(filepath: str) -> list:
    """Load log file line by line. Supports .txt and .log files."""
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return []
    if os.path.getsize(filepath) == 0:
        print("❌ File is empty.")
        return []
    ext = os.path.splitext(filepath)[1].lower()
    if ext not in [".txt", ".log"]:
        print("❌ Invalid file type. Only .txt and .log files are supported.")
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
    print(f"✅ Loaded {len(lines)} lines from '{os.path.basename(filepath)}'")
    return lines


# ══════════════════════════════════════════════
#  MODULE 2 — LOG PARSING (REGEX)
# ══════════════════════════════════════════════

def parse_logs(lines: list) -> list:
    """Parse log lines using regex. Extract timestamp, level, message."""
    parsed = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        match = LOG_PATTERN.search(line)
        if match:
            parsed.append({
                "timestamp": match.group("timestamp") or "N/A",
                "level"    : match.group("level").upper(),
                "message"  : match.group("message").strip(),
                "raw"      : line
            })
    return parsed


# ══════════════════════════════════════════════
#  MODULE 3 — LOG ANALYSIS
# ══════════════════════════════════════════════

def analyze_logs(parsed: list) -> dict:
    """Count occurrences of each log level."""
    counts = {"ERROR": 0, "WARNING": 0, "INFO": 0, "TOTAL": 0}
    for entry in parsed:
        level = entry["level"]
        if level in counts:
            counts[level] += 1
        counts["TOTAL"] += 1
    return counts


def get_critical_errors(parsed: list) -> list:
    """Return all ERROR level log entries."""
    return [e for e in parsed if e["level"] == "ERROR"]


# ══════════════════════════════════════════════
#  MODULE 4 — SEARCH & FILTER
# ══════════════════════════════════════════════

def search_logs(parsed: list, keyword: str) -> list:
    """Case-insensitive search in log messages."""
    keyword = keyword.lower()
    return [e for e in parsed if keyword in e["message"].lower()
            or keyword in e["raw"].lower()]


def filter_by_level(parsed: list, level: str) -> list:
    """Filter logs by ERROR, WARNING, or INFO."""
    return [e for e in parsed if e["level"] == level.upper()]


def filter_by_date(parsed: list, date_str: str) -> list:
    """Filter logs by date (format: YYYY-MM-DD)."""
    return [e for e in parsed if e["timestamp"].startswith(date_str)]


# ══════════════════════════════════════════════
#  MODULE 5 — REPORT GENERATION
# ══════════════════════════════════════════════

def generate_report(parsed: list, counts: dict, filepath: str = "") -> str:
    """Generate a summary report as text."""
    now  = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    name = os.path.basename(filepath) if filepath else "N/A"

    lines = []
    lines.append("=" * 55)
    lines.append("   SYSTEM LOG ANALYZER — SUMMARY REPORT")
    lines.append("   Hasnain Karimain Educational Academy")
    lines.append("=" * 55)
    lines.append(f"  Generated : {now}")
    lines.append(f"  Log File  : {name}")
    lines.append("-" * 55)
    lines.append(f"  Total Logs    : {counts['TOTAL']}")
    lines.append(f"  Total Errors  : {counts['ERROR']}")
    lines.append(f"  Total Warnings: {counts['WARNING']}")
    lines.append(f"  Total Info    : {counts['INFO']}")
    lines.append("-" * 55)

    if counts["ERROR"] > 0:
        lines.append("\n  ⚠️  CRITICAL ERRORS:")
        for e in get_critical_errors(parsed):
            lines.append(f"    [{e['timestamp']}] {e['message']}")

    lines.append("=" * 55)
    return "\n".join(lines)


def save_report_txt(report: str):
    """Save report to TXT file."""
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"✅ Report saved to '{REPORT_FILE}'")


def save_report_csv(parsed: list):
    """Save parsed logs to CSV file."""
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "level", "message"])
        writer.writeheader()
        for entry in parsed:
            writer.writerow({
                "timestamp": entry["timestamp"],
                "level"    : entry["level"],
                "message"  : entry["message"]
            })
    print(f"✅ CSV report saved to '{CSV_FILE}'")


# ══════════════════════════════════════════════
#  MODULE 6 — VISUAL CHARTS (MATPLOTLIB)
# ══════════════════════════════════════════════

def show_chart(counts: dict):
    """Display bar chart and pie chart of log levels."""
    levels = ["ERROR", "WARNING", "INFO"]
    values = [counts["ERROR"], counts["WARNING"], counts["INFO"]]
    colors = ["#f38ba8", "#f9e2af", "#a6e3a1"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor("#1e1e2e")

    # Bar Chart
    bars = ax1.bar(levels, values, color=colors, width=0.5)
    ax1.set_title("Log Level Distribution", color="white", fontsize=14)
    ax1.set_facecolor("#313244")
    ax1.tick_params(colors="white")
    ax1.spines[:].set_color("#45475a")
    for bar, val in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
                 str(val), ha="center", color="white", fontsize=12)

    # Pie Chart
    non_zero = [(v, l, c) for v, l, c in zip(values, levels, colors) if v > 0]
    if non_zero:
        v, l, c = zip(*non_zero)
        ax2.pie(v, labels=l, colors=c, autopct="%1.1f%%",
                textprops={"color": "white"})
        ax2.set_title("Log Level Percentage", color="white", fontsize=14)
        ax2.set_facecolor("#313244")
    else:
        ax2.text(0.5, 0.5, "No Data", ha="center", va="center", color="white")

    plt.tight_layout()
    plt.show()


# ══════════════════════════════════════════════
#  MODULE 7 — EXPORT TO PDF
# ══════════════════════════════════════════════

def export_pdf(report: str, counts: dict):
    """Export report and chart to PDF using matplotlib."""
    pdf_file = "log_report.pdf"
    levels = ["ERROR", "WARNING", "INFO"]
    values = [counts["ERROR"], counts["WARNING"], counts["INFO"]]
    colors = ["#f38ba8", "#f9e2af", "#a6e3a1"]

    fig = plt.figure(figsize=(12, 10))
    fig.patch.set_facecolor("#1e1e2e")

    # Report text
    ax_text = fig.add_axes([0.05, 0.45, 0.9, 0.5])
    ax_text.axis("off")
    ax_text.text(0, 1, report, fontsize=8, color="white",
                 fontfamily="monospace", va="top", wrap=True)

    # Bar chart
    ax_bar = fig.add_axes([0.05, 0.05, 0.4, 0.35])
    ax_bar.bar(levels, values, color=colors)
    ax_bar.set_title("Log Levels", color="white")
    ax_bar.set_facecolor("#313244")
    ax_bar.tick_params(colors="white")

    # Pie chart
    ax_pie = fig.add_axes([0.55, 0.05, 0.4, 0.35])
    non_zero = [(v, l, c) for v, l, c in zip(values, levels, colors) if v > 0]
    if non_zero:
        v, l, c = zip(*non_zero)
        ax_pie.pie(v, labels=l, colors=c, autopct="%1.1f%%",
                   textprops={"color": "white"})
    ax_pie.set_title("Distribution", color="white")

    plt.savefig(pdf_file, facecolor="#1e1e2e", bbox_inches="tight")
    plt.close()
    print(f"✅ PDF report saved to '{pdf_file}'")


# ══════════════════════════════════════════════
#  MODULE 8 — REAL-TIME LOG MONITORING
# ══════════════════════════════════════════════

def monitor_log(filepath: str, duration: int = 10):
    """Monitor a log file for new entries in real-time."""
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return
    print(f"\n👁️  Monitoring '{filepath}' for {duration} seconds...")
    print("   (New log entries will appear here)\n")
    with open(filepath, "r", encoding="utf-8") as f:
        f.seek(0, 2)  # Go to end of file
        end_time = time.time() + duration
        while time.time() < end_time:
            line = f.readline()
            if line:
                line = line.strip()
                if "ERROR" in line.upper():
                    print(f"  🔴 {line}")
                elif "WARNING" in line.upper():
                    print(f"  🟡 {line}")
                elif "INFO" in line.upper():
                    print(f"  🟢 {line}")
                else:
                    print(f"  ⚪ {line}")
            else:
                time.sleep(0.5)
    print("\n✅ Monitoring complete.")


# ══════════════════════════════════════════════
#  MODULE 9 — CLI MENU
# ══════════════════════════════════════════════

def cli_menu():
    print("\n" + "═" * 55)
    print("   📋  SYSTEM LOG ANALYZER & REPORT GENERATOR  📋")
    print("   Hasnain Karimain Educational Academy")
    print("═" * 55)

    parsed   = []
    counts   = {}
    filepath = ""

    while True:
        print("\n─── MAIN MENU ───")
        print("1. Load Log File")
        print("2. Analyze Logs")
        print("3. Search Logs")
        print("4. Filter Logs")
        print("5. Generate Report")
        print("6. Save Report (TXT)")
        print("7. Save Report (CSV)")
        print("8. Show Visual Chart")
        print("9. Export PDF Report")
        print("10. Real-Time Monitor")
        print("11. Launch GUI")
        print("12. Exit")

        choice = input("\nSelect option (1-12): ").strip()

        if choice == "1":
            filepath = input("Enter log file path (.txt/.log): ").strip()
            lines    = load_log_file(filepath)
            if lines:
                parsed = parse_logs(lines)
                print(f"✅ Parsed {len(parsed)} log entries.")

        elif choice == "2":
            if not parsed:
                print("⚠️  Load a log file first (Option 1).")
                continue
            counts = analyze_logs(parsed)
            print(f"\n📊 LOG ANALYSIS SUMMARY:")
            print(f"   Total Logs    : {counts['TOTAL']}")
            print(f"   🔴 Errors     : {counts['ERROR']}")
            print(f"   🟡 Warnings   : {counts['WARNING']}")
            print(f"   🟢 Info       : {counts['INFO']}")

            errors = get_critical_errors(parsed)
            if errors:
                print(f"\n   ⚠️  Critical Errors ({len(errors)}):")
                for e in errors[:5]:
                    print(f"   [{e['timestamp']}] {e['message']}")

        elif choice == "3":
            if not parsed:
                print("⚠️  Load a log file first.")
                continue
            keyword = input("Enter keyword to search: ").strip()
            results = search_logs(parsed, keyword)
            print(f"\n🔍 Found {len(results)} results for '{keyword}':")
            for e in results[:10]:
                print(f"   [{e['level']}] [{e['timestamp']}] {e['message']}")

        elif choice == "4":
            if not parsed:
                print("⚠️  Load a log file first.")
                continue
            print("Filter by:")
            print("  1. Log Level (ERROR/WARNING/INFO)")
            print("  2. Date (YYYY-MM-DD)")
            sub = input("Choose (1/2): ").strip()
            if sub == "1":
                level   = input("Enter level (ERROR/WARNING/INFO): ").strip()
                results = filter_by_level(parsed, level)
                print(f"\n📋 {len(results)} '{level.upper()}' entries:")
                for e in results[:10]:
                    print(f"   [{e['timestamp']}] {e['message']}")
            elif sub == "2":
                date    = input("Enter date (YYYY-MM-DD): ").strip()
                results = filter_by_date(parsed, date)
                print(f"\n📋 {len(results)} entries on '{date}':")
                for e in results[:10]:
                    print(f"   [{e['level']}] {e['message']}")

        elif choice == "5":
            if not parsed:
                print("⚠️  Load a log file first (Option 1).")
                continue
            counts = analyze_logs(parsed)
            report = generate_report(parsed, counts, filepath)
            print("\n" + "="*55)
            print(report)
            print("="*55 + "\n")

        elif choice == "6":
            if not parsed:
                print("⚠️  Load and analyze logs first.")
                continue
            counts = analyze_logs(parsed)
            report = generate_report(parsed, counts, filepath)
            save_report_txt(report)

        elif choice == "7":
            if not parsed:
                print("⚠️  Load a log file first.")
                continue
            save_report_csv(parsed)

        elif choice == "8":
            if not parsed:
                print("⚠️  Load and analyze logs first.")
                continue
            counts = analyze_logs(parsed)
            show_chart(counts)

        elif choice == "9":
            if not parsed:
                print("⚠️  Load and analyze logs first.")
                continue
            counts = analyze_logs(parsed)
            report = generate_report(parsed, counts, filepath)
            export_pdf(report, counts)

        elif choice == "10":
            fp  = input("Enter log file path to monitor: ").strip()
            dur = input("Monitor for how many seconds? (default 10): ").strip()
            dur = int(dur) if dur.isdigit() else 10
            monitor_log(fp, dur)

        elif choice == "11":
            print("\n🖥️  Launching GUI...")
            launch_gui()

        elif choice == "12":
            print("\n👋 Goodbye!")
            break

        else:
            print("⚠️  Invalid choice. Enter 1-12.")


# ══════════════════════════════════════════════
#  MODULE 10 — GUI (TKINTER)
# ══════════════════════════════════════════════

def launch_gui():
    """Launch Tkinter GUI for Log Analyzer."""
    root = tk.Tk()
    root.title("📋 System Log Analyzer")
    root.geometry("900x650")
    root.configure(bg="#1e1e2e")

    BG      = "#1e1e2e"
    FG      = "#cdd6f4"
    ACCENT  = "#89b4fa"
    BTN_BG  = "#313244"
    BTN_FG  = "#cdd6f4"
    RED     = "#f38ba8"
    YELLOW  = "#f9e2af"
    GREEN   = "#a6e3a1"

    parsed_data = []
    counts_data = {}
    filepath    = [""]

    # ── Title ─────────────────────────────────
    tk.Label(root, text="📋 System Log Analyzer & Report Generator",
             font=("Consolas", 14, "bold"), bg=BG, fg=ACCENT).pack(pady=8)
    tk.Label(root, text="Hasnain Karimain Educational Academy",
             font=("Consolas", 9), bg=BG, fg=FG).pack()

    # ── Top Buttons ───────────────────────────
    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack(pady=8)

    btn_cfg = dict(font=("Consolas", 9, "bold"), bg=BTN_BG, fg=BTN_FG,
                   relief="flat", padx=8, pady=5, cursor="hand2")

    def do_load():
        path = filedialog.askopenfilename(
            title="Select Log File",
            filetypes=[("Log files", "*.log *.txt"), ("All files", "*.*")])
        if not path:
            return
        filepath[0] = path
        lines = load_log_file(path)
        if lines:
            parsed_data.clear()
            parsed_data.extend(parse_logs(lines))
            do_analyze()
            status.config(text=f"✅ Loaded: {os.path.basename(path)} — {len(parsed_data)} entries", fg=GREEN)

    def do_analyze():
        if not parsed_data:
            messagebox.showwarning("Warning", "Load a log file first!")
            return
        counts_data.update(analyze_logs(parsed_data))
        # Update stats
        total_lbl.config(text=f"Total: {counts_data['TOTAL']}")
        error_lbl.config(text=f"🔴 Errors: {counts_data['ERROR']}")
        warn_lbl.config(text=f"🟡 Warnings: {counts_data['WARNING']}")
        info_lbl.config(text=f"🟢 Info: {counts_data['INFO']}")
        # Show all logs
        show_logs(parsed_data)

    def show_logs(data):
        log_box.config(state="normal")
        log_box.delete("1.0", "end")
        for e in data:
            tag = e["level"]
            log_box.insert("end", f"[{e['level']}] [{e['timestamp']}] {e['message']}\n", tag)
        log_box.config(state="disabled")

    def do_search():
        keyword = search_entry.get().strip()
        if not keyword:
            return
        results = search_logs(parsed_data, keyword)
        show_logs(results)
        status.config(text=f"🔍 Found {len(results)} results for '{keyword}'", fg=ACCENT)

    def do_filter():
        level = filter_var.get()
        if level == "ALL":
            show_logs(parsed_data)
        else:
            results = filter_by_level(parsed_data, level)
            show_logs(results)
        status.config(text=f"📋 Filtered by: {level}", fg=ACCENT)

    def do_save_txt():
        if not parsed_data:
            messagebox.showwarning("Warning", "Load a log file first!")
            return
        report = generate_report(parsed_data, counts_data, filepath[0])
        save_report_txt(report)
        status.config(text=f"✅ TXT report saved!", fg=GREEN)

    def do_save_csv():
        if not parsed_data:
            messagebox.showwarning("Warning", "Load a log file first!")
            return
        save_report_csv(parsed_data)
        status.config(text=f"✅ CSV report saved!", fg=GREEN)

    def do_chart():
        if not counts_data:
            messagebox.showwarning("Warning", "Analyze logs first!")
            return
        show_chart(counts_data)

    def do_pdf():
        if not parsed_data:
            messagebox.showwarning("Warning", "Load a log file first!")
            return
        report = generate_report(parsed_data, counts_data, filepath[0])
        export_pdf(report, counts_data)
        status.config(text="✅ PDF exported!", fg=GREEN)

    tk.Button(btn_frame, text="📂 Load File",   command=do_load,     **btn_cfg).grid(row=0, column=0, padx=4)
    tk.Button(btn_frame, text="📊 Analyze",     command=do_analyze,  **btn_cfg).grid(row=0, column=1, padx=4)
    tk.Button(btn_frame, text="💾 Save TXT",    command=do_save_txt, **btn_cfg).grid(row=0, column=2, padx=4)
    tk.Button(btn_frame, text="💾 Save CSV",    command=do_save_csv, **btn_cfg).grid(row=0, column=3, padx=4)
    tk.Button(btn_frame, text="📈 Show Chart",  command=do_chart,    **btn_cfg).grid(row=0, column=4, padx=4)
    tk.Button(btn_frame, text="📄 Export PDF",  command=do_pdf,      **btn_cfg).grid(row=0, column=5, padx=4)

    # ── Stats Bar ─────────────────────────────
    stats_frame = tk.Frame(root, bg="#313244")
    stats_frame.pack(fill="x", padx=20, pady=4)

    total_lbl = tk.Label(stats_frame, text="Total: 0", font=("Consolas", 10, "bold"), bg="#313244", fg=FG)
    error_lbl = tk.Label(stats_frame, text="🔴 Errors: 0",   font=("Consolas", 10, "bold"), bg="#313244", fg=RED)
    warn_lbl  = tk.Label(stats_frame, text="🟡 Warnings: 0", font=("Consolas", 10, "bold"), bg="#313244", fg=YELLOW)
    info_lbl  = tk.Label(stats_frame, text="🟢 Info: 0",     font=("Consolas", 10, "bold"), bg="#313244", fg=GREEN)

    total_lbl.pack(side="left", padx=15, pady=6)
    error_lbl.pack(side="left", padx=15)
    warn_lbl.pack(side="left",  padx=15)
    info_lbl.pack(side="left",  padx=15)

    # ── Search & Filter ───────────────────────
    sf_frame = tk.Frame(root, bg=BG)
    sf_frame.pack(fill="x", padx=20, pady=4)

    tk.Label(sf_frame, text="🔍 Search:", font=("Consolas", 10), bg=BG, fg=FG).pack(side="left")
    search_entry = tk.Entry(sf_frame, font=("Consolas", 10), bg="#313244", fg=FG,
                            insertbackground=FG, relief="flat", bd=4, width=25)
    search_entry.pack(side="left", padx=6)
    tk.Button(sf_frame, text="Search", command=do_search, **btn_cfg).pack(side="left", padx=4)

    tk.Label(sf_frame, text="  Filter:", font=("Consolas", 10), bg=BG, fg=FG).pack(side="left", padx=(10,0))
    filter_var = tk.StringVar(value="ALL")
    filter_menu = ttk.Combobox(sf_frame, textvariable=filter_var,
                                values=["ALL", "ERROR", "WARNING", "INFO"],
                                width=10, state="readonly")
    filter_menu.pack(side="left", padx=4)
    tk.Button(sf_frame, text="Filter", command=do_filter, **btn_cfg).pack(side="left", padx=4)

    # ── Log Display ───────────────────────────
    log_box = scrolledtext.ScrolledText(root, height=22, font=("Consolas", 9),
                                        bg="#181825", fg=FG, relief="flat",
                                        bd=5, state="disabled")
    log_box.pack(fill="both", expand=True, padx=20, pady=6)

    # Color tags for log levels
    log_box.tag_config("ERROR",   foreground=RED)
    log_box.tag_config("WARNING", foreground=YELLOW)
    log_box.tag_config("INFO",    foreground=GREEN)

    # ── Status Bar ────────────────────────────
    status = tk.Label(root, text="Ready — Load a log file to begin",
                      font=("Consolas", 9), bg="#313244", fg=FG, anchor="w")
    status.pack(fill="x", padx=20, pady=4)

    root.mainloop()


# ─────────────────────────────────────────────
if __name__ == "__main__":
    cli_menu()
