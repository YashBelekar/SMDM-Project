"""Builds A3.pptx (exactly 5 slides) from output/analysis_results.csv and graphs/."""
from pathlib import Path
import pandas as pd
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import PP_ALIGN

ROOT = Path(__file__).parent
NAVY, LIGHT, WHITE, ORANGE = (RGBColor.from_string(c) for c in ("0B2545", "DCEBFA", "FFFFFF", "E76F51"))
r = pd.read_csv(ROOT/"output"/"analysis_results.csv")
v = {(m, g): x for m, g, x in r.itertuples(index=False)}
a = lambda m, g="all": v[(m, g)]
money = lambda x: f"{'-' if x < 0 else ''}${abs(x):,.2f}"

prs = Presentation()
prs.slide_width, prs.slide_height = I(13.333), I(7.5)

def box(s, x, y, w, h, text, size=14, fill=None, color=NAVY, bold=False, shape=S.RECTANGLE, center=False):
    b = s.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    b.line.fill.background(); b.shadow.inherit = False
    if fill is None: b.fill.background()
    else: b.fill.solid(); b.fill.fore_color.rgb = fill
    tf = b.text_frame; tf.word_wrap = True; tf.text = text
    for p in tf.paragraphs:
        p.alignment = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
        p.font.size, p.font.bold, p.font.name = Pt(size), bold, "Calibri"
        p.font.color.rgb = color
    return b

def slide(n, title):
    s = prs.slides.add_slide(prs.slide_layouts[5])
    t = s.shapes.title
    t.left, t.top, t.width, t.height = I(0), I(0), prs.slide_width, I(1.05)
    t.fill.solid(); t.fill.fore_color.rgb = NAVY
    t.text = f"   {title}"
    p = t.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT; p.font.size = Pt(30); p.font.bold = True; p.font.color.rgb = WHITE
    box(s, .4, 7.02, 12.5, .35, f"Zeal College of Engineering and Research, Pune  |  AI & DS  |  SMDM 2026–27  |  Group A3  |  {n}/5", 11)
    return s

def table(s, x, y, w, rows, size=14, rowh=.38):
    t = s.shapes.add_table(len(rows), len(rows[0]), I(x), I(y), I(w), I(rowh*len(rows))).table
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = str(val); c.fill.solid()
            c.fill.fore_color.rgb = NAVY if i == 0 else (LIGHT if i % 2 else WHITE)
            p = c.text_frame.paragraphs[0]; p.font.size = Pt(size)
            p.font.color.rgb = WHITE if i == 0 else NAVY; p.font.bold = i == 0

def picture(s, name, x, y, w):
    s.shapes.add_picture(str(ROOT/"graphs"/name), I(x), I(y), width=I(w))

# Slide 1
s = slide(1, "Dataset Introduction")
box(s, .5, 1.35, 12.3, 1, "How different are the prices of new and used games on eBay?", 26, LIGHT, bold=True, shape=S.ROUNDED_RECTANGLE, center=True)
for i, (num, label) in enumerate([("rows", "Rows"), ("columns", "Columns"), ("missing", "Missing values")]):
    box(s, .5+i*4.2, 2.6, 3.9, 1.25, f"{int(a(num))}\n{label}", 24, NAVY, WHITE, True, S.ROUNDED_RECTANGLE, True)
table(s, .5, 4.15, 12.3, [["Item", "Details"],
    ["Dataset", "openintro mariokart: Wii Mario Kart eBay auctions, October 2009"],
    ["Data types", f"{int(a('numeric_columns'))} numerical, {int(a('text_columns'))} text/categorical"],
    ["Variables used", "total_pr (numerical, USD) and cond (new / used)"],
    ["Population", "All eBay auctions of Wii Mario Kart"],
    ["Sample", f"The {int(a('rows'))} auctions collected"]], 16, .45)

# Slide 2
s = slide(2, "Summary Statistics of total_pr")
names = ["Mean", "Median", "Mode", "Range", "Variance", "Standard deviation", "Skewness"]
table(s, .6, 1.45, 6.2, [["Statistic", "Value"]] + [[n, f"{a(n):,.2f}" + (" USD²" if n == "Variance" else "" if n == "Skewness" else " USD")] for n in names], 18, .55)
med = abs(a("Skewness")) > .5
box(s, 7.3, 1.45, 5.4, 1.5, f"Better average: {'MEDIAN' if med else 'MEAN'}\n{money(a('Median' if med else 'Mean'))}", 26, NAVY, WHITE, True, S.ROUNDED_RECTANGLE, True)
box(s, 7.3, 3.2, 5.4, 2.7, (f"Why?\nSkewness is {a('Skewness'):.2f}, so the data is strongly lopsided or has extreme values.\nThe median is less affected by them than the mean." if med
    else f"Why?\nSkewness is {a('Skewness'):.2f}, so the data is fairly symmetric.\nThe mean uses every value and represents it well."), 19, LIGHT, shape=S.ROUNDED_RECTANGLE)

# Slide 3
s = slide(3, "Graphs and Outliers")
for i, name in enumerate(["histogram.png", "boxplot.png", "group_comparison.png"]):
    picture(s, name, .35+i*4.25, 1.3, 4.1)
table(s, .5, 4.35, 4.6, [["IQR measure", "Value"]] + [[n, money(a(n))] for n in ["Q1", "Q3", "IQR", "Lower limit", "Upper limit"]] + [["Outliers", int(a("Outliers"))]], 13, .36)
box(s, 5.5, 4.35, 7.3, 2.5, f"Observations\n1. Skewness {a('Skewness'):.2f}; mean {money(a('Mean'))}, median {money(a('Median'))}.\n2. {int(a('Outliers'))} prices lie outside the IQR limits; the maximum is {money(a('Maximum'))}.\n3. Median price: new {money(a('median','new'))}, used {money(a('median','used'))}.", 18, LIGHT, shape=S.ROUNDED_RECTANGLE)

# Slide 4
s = slide(4, "Random Sampling and CLT")
for i, step in enumerate(["Population\n" + f"{int(a('rows'))} prices", "Draw 30\nwith replacement", "Find the\nsample mean", "Repeat\n1000 times"]):
    box(s, .5+i*3.15, 1.3, 2.8, .95, step, 17, LIGHT if i % 2 else NAVY, NAVY if i % 2 else WHITE, True, S.CHEVRON, True)
picture(s, "sampling_distribution.png", .4, 2.5, 6.4)
table(s, 7.1, 2.55, 5.7, [["Comparison", "Value"]] + [[n, money(a(n))] for n in ["Population mean", "Mean of sample means", "SD of sample means", "Theoretical SE"]], 15, .45)
box(s, 7.1, 5.0, 5.7, 1.8, f"Central Limit Theorem\nAverages of many random samples tend towards a bell shape, centred near the population mean with spread near σ/√30.\nSkew of sample means here: {a('Skew of sample means'):.2f}", 16, LIGHT, shape=S.ROUNDED_RECTANGLE)

# Slide 5
s = slide(5, "Conclusion: New vs Used")
table(s, .5, 1.4, 5.8, [["Measure", "New", "Used"], ["Count"] + [int(a("count", g)) for g in ("new", "used")]] +
      [[label] + [money(a(k, g)) for g in ("new", "used")] for label, k in
       [("Mean", "mean"), ("Median", "median"), ("Std. deviation", "std"), ("Minimum", "min"), ("Maximum", "max"), ("Mean, no outliers", "mean_clean")]], 15, .44)
picture(s, "final_comparison.png", 6.6, 1.35, 6.3)
gap = a("Median gap")
box(s, .5, 5.5, 12.3, 1.35, f"Answer: the typical new game sold for {money(abs(gap))} {'more' if gap >= 0 else 'less'} than a used one (median).\nMean gap: {money(a('Mean gap'))} with all data, {money(a('Clean mean gap'))} without outliers (new minus used).", 20, NAVY, WHITE, True, S.ROUNDED_RECTANGLE, True)

prs.save(ROOT/"A3.pptx")
print("Saved A3.pptx with", len(prs.slides), "slides")
