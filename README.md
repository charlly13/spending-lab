# Family spending

How does the share spent on food change with household income?

**PSA · 2023 family expenditure survey** · Nicole Charlly Matanguihan

[Live dashboard](https://nicole-matanguihan.endearingbull2.chatgpt.site/spending-lab/) · [Python analysis](build.py) · [Checks](test.py)

Download the repository and open index.html in a browser. Change **area** and **per capita income** to explore the results offline. The chart highlights the largest displayed value in orange.

![Key figures from the analysis](preview.svg)

## Findings

Nationally, food and non-alcoholic beverages took **57.6%** of spending in the lowest per-capita income decile versus **26.7%** in the highest, a 30.9 percentage-point gap. In Quezon City the gap was 28.2 points. Differences in shares alone do not show which group spent more pesos.

This is a new portfolio rebuild of the personal budgeting project. [Download the Excel tracker](budget.xlsx). Make a copy for one month and replace the fictional entries. Set plans in B4:B8 and use the category dropdowns in Transactions. Check unassigned payments before reading the balance. Sample totals are ₱21,000 planned, ₱18,430 spent and ₱2,570 remaining. Bills exceed plan by ₱200.

[PSA OpenSTAT metadata](https://openstat.psa.gov.ph/Metadata/1E3ATME0) · [Table 7 API](https://openstat.psa.gov.ph/PXWeb/api/v1/en/DB/1E/IE/0071E3ATME0.px). The checked-in extract preserves six percentage series for three areas and three income groups with shorter labels. It excludes the monetary total and nested subcategories. Run `python build.py --refresh` to query PSA again. Rebuilding replaces the sample workbook. Keep personal edits in a separate file.

## Recommended action

Use actual expenses to set a budget. Try editing the separate sample tracker and check which categories exceed their plans.

## Scope

Philippine Statistics Authority, 2023 Family Income and Expenditure Survey, Table 7. Shares use each group’s total expenditure. Only six categories are shown. Housing includes utilities and fuels. The workbook uses fictional payments.

## Reproduce

Use Python 3.12 in the repository root, preferably in a fresh virtual environment. The pinned dependencies below were tested with Python 3.12.

```sh
python -m pip install -r requirements.txt
python build.py
python test.py
```

The build regenerates data.js. Reload index.html to view the results. The page uses local HTML, CSS and JavaScript with no external scripts.

Keep personal copies of the workbook outside this public repository. The included workbook uses fictional transactions.
