const groups=Object.keys(data.views);
const metrics=data.columns.slice(1);
function report(group,index){
  const rows=data.views[group];
  const f=rows[0], diff=(f[2]-f[3]).toFixed(1);
  return {
    kpis:[['Food & drinks',pct(f[index+1])],['Housing',pct(rows[1][index+1])],['Transport',pct(rows[2][index+1])],['Health',pct(rows[4][index+1])]],
    title:'Share of spending · '+metrics[index],
    series:rows.map(r=>[r[0],r[index+1]]),format:pct,
    tables:[[data.columns,rows]],
    note:'In '+group+', the lowest income tenth spent '+pct(f[2])+' on food and non-alcoholic drinks, compared with '+pct(f[3])+' for the highest tenth. The gap was '+diff+' percentage points.'
  };
}
