"""Rebuild selected PSA shares and a separate example Excel budget."""
import csv
from datetime import datetime
import json
from pathlib import Path
import urllib.request
import xlsxwriter

URL = 'https://openstat.psa.gov.ph/PXWeb/api/v1/en/DB/1E/IE/0071E3ATME0.px'
AREAS = {'0': 'Philippines', '1': 'NCR', '6': 'Quezon City'}
GROUPS = {'0': 'All incomes', '1': 'Lowest tenth', '10': 'Highest tenth'}
CATEGORIES = {'1': 'Food & non-alcoholic drinks', '27': 'Housing & utilities',
              '30': 'Transport', '31': 'Information & communication',
              '29': 'Health', '33': 'Education'}


def fetch():
    selections = {'Region, Province, and HUC': AREAS, 'Major Expenditure Group': CATEGORIES,
                  'Indicator': GROUPS}
    query = [{'code': c, 'selection': {'filter': 'item', 'values': list(v)}}
             for c, v in selections.items()]
    body = json.dumps({'query': query, 'response': {'format': 'json'}}).encode()
    req = urllib.request.Request(URL, data=body, headers={'Content-Type': 'application/json'})
    extract(json.loads(urllib.request.urlopen(req, timeout=60).read()))


def extract(payload):
    values = {tuple(r['key']): r['values'][0] for r in payload['data']}
    with open('shares.csv', 'w', newline='', encoding='utf8') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['Area', 'Category', *GROUPS.values()])
        for a, area in AREAS.items():
            for c, label in CATEGORIES.items():
                out.writerow([area, label, *(values[a, c, g] for g in GROUPS)])


def analyze():
    views = {a: [] for a in AREAS.values()}
    with open('shares.csv', encoding='utf8') as f:
        reader = csv.reader(f)
        columns = next(reader)
        for area, label, *values in reader:
            views[area].append([label, *map(float, values)])
    return {'columns': columns[1:], 'views': views}


def budget():
    plan = {'Housing': 9000, 'Food': 6000, 'Transport': 2000, 'Bills': 2500, 'Other': 1500}
    entries = [('Housing', 'Rent', 9000), ('Food', 'Groceries', 2450),
               ('Transport', 'Transit pass', 1500), ('Bills', 'Utilities', 1800),
               ('Other', 'Books', 650), ('Food', 'Market', 2130), ('Bills', 'Internet', 900)]
    with xlsxwriter.Workbook('budget.xlsx') as book:
        book.set_properties({'created': datetime(2026, 1, 1), 'title': 'Sample budget in PHP'})
        head = book.add_format({'bg_color': '#103b38', 'font_color': 'white', 'bold': True,
                                'valign': 'vcenter'})
        cash = book.add_format({'num_format': '#,##0.00;[Red](#,##0.00)'})
        edit = book.add_format({'font_color': '#155889', 'num_format': '#,##0.00'})
        date = book.add_format({'num_format': 'dd mmm yyyy', 'font_color': '#155889'})
        tab = book.add_worksheet('Budget')
        log = book.add_worksheet('Transactions')
        for sheet, title, labels in [
                (tab, 'Sample monthly budget   /   Philippine pesos', ['Category', 'Plan', 'Spent', 'Remaining']),
                (log, 'Fictional transactions   /   Replace before use', ['Date', 'Category', 'Detail', 'Amount'])]:
            sheet.hide_gridlines(2)
            sheet.set_column('A:D', 21)
            sheet.merge_range('A1:D1', title, head)
            sheet.set_row(0, 32)
            sheet.write_row('A3', labels, head)
            sheet.freeze_panes(3, 0)
        log.set_column('A:A', 21, date)
        log.set_column('D:D', 21, edit)
        log.data_validation('B4:B503', {'validate': 'list', 'source': list(plan)})
        log.data_validation('D4:D503', {'validate': 'decimal', 'criteria': '>=', 'value': 0})
        for i, (cat, desc, amount) in enumerate(entries):
            log.write_datetime(i+3, 0, datetime(2026, 5, 1+i*3), date)
            log.write_row(i+3, 1, [cat, desc, amount])
        for i, (category, target) in enumerate(plan.items(), 4):
            used = sum(v for cat, _, v in entries if cat == category)
            tab.write('A'+str(i), category)
            tab.write('B'+str(i), target, edit)
            tab.write_formula(f'C{i}', f'=SUMIF(Transactions!$B$4:$B$503,A{i},Transactions!$D$4:$D$503)', cash, used)
            tab.write_formula(f'D{i}', f'=B{i}-C{i}', cash, target-used)
        tab.write('A9', 'Total', head)
        total = sum(plan.values())
        spent = sum(v for _, _, v in entries)
        for col, val in zip('BCD', (total, spent, total-spent)):
            tab.write_formula(col+'9', f'=SUM({col}4:{col}8)', cash, val)
        tab.write('A11', 'Unassigned PHP')
        tab.write_formula('C11', '=SUM(Transactions!D4:D503)-C9', cash, 0)
        for i, note in enumerate(['Use one copy per month. All sample amounts are fictional.',
                'Edit blue plan amounts and replace the Transactions entries in rows 4–503.',
                'Choose a category for each payment. Check that unassigned PHP is zero.',
                'Remaining excludes unassigned payments. Negative values indicate overspending.'], 13):
            tab.merge_range(f'A{i}:D{i}', note)


if __name__ == '__main__':
    import sys
    if '--refresh' in sys.argv:
        fetch()
    Path('data.js').write_text('const data = ' + json.dumps(analyze(), indent=2) + ';\n', encoding='utf8')
    budget()

