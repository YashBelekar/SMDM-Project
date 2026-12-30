"""One command: run the notebook, build the slides, verify every output."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).parent
def run(*args):
    subprocess.run([sys.executable, *args], cwd=ROOT, check=True)
run("-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", "notebooks/A3.ipynb")
run("make_ppt.py")
from pptx import Presentation
import pandas as pd
files = ["data/mariokart.csv", "output/analysis_results.csv", "A3.pptx"] + [f"graphs/{n}.png" for n in
         ["histogram", "boxplot", "group_comparison", "sampling_distribution", "final_comparison"]]
for f in files:
    assert (ROOT/f).stat().st_size > 0, f
    print("OK", f)
deck = Presentation(ROOT/"A3.pptx")
assert len(deck.slides) == 5
text = " ".join(c.text for s in deck.slides for sh in s.shapes if sh.has_table for row in sh.table.rows for c in row.cells)
res = pd.read_csv(ROOT/"output/analysis_results.csv").set_index(["metric", "group"])["value"]
price = pd.read_csv(ROOT/"data/mariokart.csv")["total_pr"]
for name, value in [("Mean", price.mean()), ("Median", price.median())]:
    assert abs(res[(name, "all")] - value) < 1e-9 and f"{value:,.2f}" in text, name
print("OK 5 slides; mean and median match the data\nALL CHECKS PASSED")
