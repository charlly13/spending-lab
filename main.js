'use strict';
const $ = id => document.getElementById(id);
const num = n => n == null ? '—' : n.toLocaleString('en-GB');
const pct = n => n == null ? '—' : n.toFixed(1)+'%';
const money = n => '£'+num(Math.round(n));
function populate(id, options) {
  for (const text of options) $(id).add(new Option(text,text));
  $(id).onchange = render;
}

function render() {
  const result = report($('group').value, $('metric').selectedIndex);
  $('insight').textContent = result.note;
  $('heading').textContent = result.title;
  $('cards').replaceChildren();
  for(const [term,value] of result.kpis){
    const card=document.createElement('div');
    const label=document.createElement('dt');
    const figure=document.createElement('dd');
    label.textContent=term;
    figure.textContent=value;
    card.append(label,figure);
    $('cards').append(card);
  }
  $('chart').replaceChildren();
  const max=Math.max(1,...result.series.map(r=>r[1]));
  for (const [text,value] of result.series){
    const line=document.createElement('div');
    line.className='line';
    const name=document.createElement('span');
    name.textContent=text;
    const bar=document.createElement('div');
    const fill=document.createElement('i');
    fill.style.width=(value/max)*100+'%';
    if(value===max) fill.className='peak';
    bar.append(fill);
    const label=document.createElement('b');
    label.textContent=result.format(value);
    line.append(name,bar,label);
    $('chart').append(line);
  }
  $('details').replaceChildren();
  for(const [columns,rows] of result.tables){
    const wrap=document.createElement('div');
    wrap.className='scroll';
    wrap.tabIndex=0;
    const table=document.createElement('table');
    for(const [index,row] of [columns,...rows].entries()){
      const tr=table.insertRow();
      for(const value of row){
        const cell=document.createElement(index?'td':'th');
        cell.textContent=typeof value==='string'?value:num(value);
        tr.append(cell);
      }
    }
    wrap.append(table);
    $('details').append(wrap);
  }
}
populate('group',groups);
populate('metric',metrics);
render();

