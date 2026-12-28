import json
from pathlib import Path

data = json.loads(Path('data.js').read_text(encoding='utf8').split(' = ', 1)[1].strip()[:-1])
from openpyxl import load_workbook
from build import analyze
assert analyze()==data
assert data['views']['Philippines'][0][1:]==[40.9,57.6,26.7]
assert all(len(rows)==6 for rows in data['views'].values())
wb=load_workbook('budget.xlsx',data_only=True)
formulas=load_workbook('budget.xlsx')['Budget']
tab=wb['Budget']
entries=list(wb['Transactions'].iter_rows(min_row=4,values_only=True))
for i in range(4,9):
    spent=sum(value for _,cat,_,value in entries if cat==tab[f'A{i}'].value)
    assert formulas[f'C{i}'].value==f'=SUMIF(Transactions!$B$4:$B$503,A{i},Transactions!$D$4:$D$503)'
    assert formulas[f'D{i}'].value==f'=B{i}-C{i}'
    assert spent==tab[f'C{i}'].value
    assert tab[f'B{i}'].value-spent==tab[f'D{i}'].value
for col,expected in zip('BCD',(21000,18430,2570)):
    assert formulas[col+'9'].value==f'=SUM({col}4:{col}8)'
    assert tab[col+'9'].value==sum(tab[f'{col}{i}'].value for i in range(4,9))==expected
assert tab['C11'].value==0 and tab['D7'].value==-200
print('Passed spending-lab')
