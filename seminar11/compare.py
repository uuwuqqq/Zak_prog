from timeit import repeat

import report
import report_slow

rows = report.load_measurements("measurements.csv")

for module in [report_slow, report]:
    times = repeat(lambda: module.build_report(rows), number=1, repeat=5)
    print(f"{module.__name__}: {min(times):.3f} s")