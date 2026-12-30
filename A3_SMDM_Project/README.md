# 🎮 How Different Are the Prices of New and Used Games on eBay?

| 🏫 College | Zeal College of Engineering and Research, Pune |
|---|---|
| 🤖 Department / Class | AI & DS, Third Year B.Tech |
| 📊 Subject | Statistical Methods for Data Modelling (SMDM) |
| 📅 Year / Group | 2026–2027 / A3 |

## ❓ Research question
How different are the prices of new and used Mario Kart games sold on eBay?

## 🗂️ Dataset
openintro `mariokart`: 143 Wii Mario Kart auctions (October 2009), 12 variables. Main column `total_pr`
(auction + shipping, USD); group column `cond`. `rownames` is ignored if present.
Info: https://www.openintro.org/data/index.php?data=mariokart

## 🛠️ Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Jupyter, python-pptx

## 🔄 Workflow
```mermaid
flowchart LR
  A[📥 Download CSV] --> B[📓 A3.ipynb] --> C[📈 5 graphs]
  B --> D[🧾 analysis_results.csv]
  C --> E[📽️ A3.pptx]
  D --> E
```

## 📁 Structure
```
A3_SMDM_Project/
├── data/mariokart.csv            (created on first run)
├── notebooks/A3.ipynb
├── graphs/                       (5 PNGs, created on run)
├── output/analysis_results.csv   (created on run)
├── make_ppt.py
├── run_all.py
├── A3.pptx                       (created on run)
├── requirements.txt
└── README.md
```

## 🚀 Run in GitHub Codespaces (from this folder)
1. Install: `pip install -r requirements.txt`
2. Everything at once: `python run_all.py`

Or step by step:
- Notebook: open `notebooks/A3.ipynb`, select the Python kernel, click **Run All**.
- Slides: `python make_ppt.py` (after the notebook).

✅ Success ends with `ALL CHECKS PASSED`.

**If the download fails:** get `mariokart.csv` from the dataset page above, drag it into `data/`, run again.

## 🎤 4-minute talk plan
| Slide | Topic | Time |
|---|---|---|
| 1 | Question and dataset | 40 s |
| 2 | Summary statistics | 50 s |
| 3 | Graphs and outliers | 55 s |
| 4 | Sampling and CLT | 55 s |
| 5 | Answer | 40 s |

## 🧠 Viva quick answers
| Question | Answer |
|---|---|
| Why median? | Extreme values pull the mean more than the median. |
| What is IQR? | Q3 − Q1; limits are 1.5 × IQR beyond the quartiles. |
| Why `replace=True`? | Each draw comes from the same population, so draws are independent. |
| Standard error? | σ/√n: the expected spread of sample means. |
| Why seed 42? | Same random samples every run. |
| Why compare without outliers? | To see how much a few extreme listings change the result. |
