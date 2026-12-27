"""Build evaluation_sheet.xlsx from both result files, after you have marked them."""
import csv, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

runs = {"Before (no rewrite)": "eval/results_before.csv", "After (rewrite)": "eval/results_after.csv"}
wb = Workbook()
summary = wb.active
summary.title = "Summary"
summary.append(["Metric", *runs])
columns = []
for name, path in runs.items():
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    if any(r["correct"] not in ("0", "1") or r["made_up"] not in ("0", "1") for r in rows):
        sys.exit(f"Mark every 'correct' and 'made_up' cell with 1 or 0 in {path}")
    ws = wb.create_sheet(name)
    ws.append(list(rows[0]))
    for r in rows:
        ws.append([int(v) if k in ("correct", "made_up", "auto_score", "right_page_found") and v else
                   float(v) if k in ("seconds", "model_memory_gb") else v for k, v in r.items()])
    for cell in ws[1]:
        cell.font = Font(bold=True)
        ws.column_dimensions[cell.column_letter].width = 16
    ws.column_dimensions["C"].width = ws.column_dimensions["F"].width = 60
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    paged = [r for r in rows if r["right_page_found"] in ("0", "1")]
    columns.append([
        sum(int(r["correct"]) for r in rows) / len(rows),
        sum(int(r["right_page_found"]) for r in paged) / len(paged) if paged else "not measured",
        sum(float(r["seconds"]) for r in rows) / len(rows),
        float(rows[0]["model_memory_gb"]),
        sum(int(r["made_up"]) for r in rows) / len(rows),
    ])
labels = ["Accuracy", "Right page retrieved", "Average response (s)", "Model memory (GB)", "Made-up rate"]
for i, label in enumerate(labels):
    summary.append([label, *[c[i] for c in columns]])
for row, fmt in zip(range(2, 7), ["0%", "0%", "0.00", "0.00", "0%"]):
    for cell in summary[row][1:]:
        cell.number_format = fmt
for col in "ABC":
    summary.column_dimensions[col].width = 24
for cell in summary[1]:
    cell.font = Font(bold=True)
wb.save("eval/evaluation_sheet.xlsx")
for row in summary.iter_rows(values_only=True):
    print(row)
