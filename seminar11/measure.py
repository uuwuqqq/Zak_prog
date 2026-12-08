from time import perf_counter
from report_slow import build_report, load_measurements
start=perf_counter()
# замер 1: только чтение
rows = load_measurements("measurements.csv")
elapsed = perf_counter() - start
# замер 2: только расчёт
start1=perf_counter()
report = build_report(rows)
elapsed1 = perf_counter() - start1
print(f"{elapsed:.3f} s")
print(f"{elapsed1:.3f} s")