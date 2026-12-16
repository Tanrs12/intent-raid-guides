"""Generate the guide and review from the same data verified against the ZIP."""
from pathlib import Path
from html import escape as h
import json,itertools,sys
d=Path(__file__).resolve().parent
db=json.loads((d/'MECHANIC_REVIEW.json').read_text(encoding='utf8'))
rows=db['mechanics']
version=db['version']
parts=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Raid calls · INTent</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#0b111c;color:#ecf2fa;font:16px/1.5 system-ui}main{max-width:970px;margin:auto;padding:28px 20px 70px}nav{display:flex;flex-wrap:wrap;gap:8px 18px}a{color:#86d3ff}h1{font-size:clamp(34px,6vw,58px);letter-spacing:-.04em;margin:28px 0 4px}p,small{color:#b4c5d6}h2{font-size:24px;margin:36px 0 12px}section{scroll-margin-top:100px}article{display:grid;grid-template-columns:1fr 1.65fr;gap:6px 18px;padding:14px 16px;border-top:1px solid #293849;background:#121e2d}article:first-of-type{border-radius:10px 10px 0 0}article:last-child{border-radius:0 0 10px 10px}strong{color:#f9da8d}small{display:block}em{color:#78e1cc;font-style:normal;display:block}form{position:sticky;top:0;background:#0b111cf7;padding:12px 0;display:flex;gap:8px;z-index:1}input,select{min-width:0;background:#17283a;color:white;border:1px solid #425f78;font:inherit;border-radius:8px;padding:10px}input{flex:1}select{max-width:45%}[hidden]{display:none}summary{cursor:pointer;color:#86d3ff;font-size:14px}details{margin-top:5px}details p{font-size:15px;margin:.4em 0}details a{margin-right:12px}@media(max-width:580px){article{grid-template-columns:1fr}section{scroll-margin-top:90px}}
</style><main><nav><a href="./">Hyjal Summit</a><a href="barrow-deeps.html">Barrow Deeps</a><a href="onyxia.html">Onyxia</a><a href="updates.html">Release notes</a></nav><h1>Raid calls</h1>''']
parts.append(f'<p>INTent {h(version)} · {len(rows)} mechanics. These are instructions, not a guarantee of advance warnings. Keep original boss warnings enabled. Personal calls require a matching player aura.</p>')
parts.append('''<form onsubmit="return false"><input type="search" aria-label="Find a boss or ability" placeholder="Boss or ability"><select aria-label="Role"><option value="">All roles</option><option value="tank">Tank</option><option value="heal">Healer</option><option value="dps">DPS</option></select></form><small id="count" aria-live="polite"></small>''')
review=['# Instruction changes since 0.5.35 through '+version,'','Generated from [the mechanic database](MECHANIC_REVIEW.json). Confidence concerns tactics, not live addon delivery.']
for i,rs in itertools.groupby(rows,key=lambda x:x['encounter']):
 group=list(rs);name=group[0]['boss']
 parts.append(f'<section id="boss-{i}"><h2>{h(name)}</h2>')
 if i==3488:parts.append('<p>Provisional. Three partial pulls, no ranked kill in this review.</p>')
 for r in group:
  role=r['role'];label={'all':'All roles','tank':'Tank','heal':'Healer','dps':'DPS','tank,heal':'Tank and healer','tank,dps':'Tank and DPS'}.get(role,role)
  parts.append(f'<article data-role="{h(role)}"><div><strong>{h(r["name"])}</strong><small>{h(label)}</small></div><div>{h(r["new"])}')
  if r.get('iconAction'):parts.append('<em>Debuff icon · '+h(r['iconAction'])+'</em>')
  if r.get('personal'):parts.append('<em>On you · '+h(r['personal'])+'</em>')
  if r['old']!=r['new']:
   links=' '.join(f'<a href="{h(s)}">Source {j+1}</a>' for j,s in enumerate(r['sources']))
   parts.append(f'<details><summary>Mechanic and evidence</summary><p>{h(r["mechanic"])}</p><small>{h(r["confidence"].capitalize())} confidence · Offline review</small>{links}</details>')
   review+=['',f'## {name} · {r["name"]}', '',f'- Previous · {r["old"] or "No prior cue"}',f'- Current · {r["new"]}',f'- Mechanic · {r["mechanic"]}',f'- Reason · {r["why"]}',f'- Confidence · {r["confidence"]}', '- Evidence · '+' · '.join(f'[Source {j+1}]({s})' for j,s in enumerate(r['sources']))]
   if r.get('iconAction'):review.append('- Icon · '+r['iconAction'])
   if r.get('personal'):review.append('- Personal · '+r['personal'])
  parts.append('</div></article>')
 parts.append('</section>')
parts.append('''</main><script>
const search=document.querySelector('input'),role=document.querySelector('select');
function filter(){
 let n=0;
 for(const section of document.querySelectorAll('section')){
  let hits=0;
  for(const a of section.querySelectorAll('article')){
   const text=section.querySelector('h2').textContent+' '+a.querySelector('strong').textContent;
   a.hidden=!(text.toLowerCase().includes(search.value.trim().toLowerCase())&&(!role.value||a.dataset.role==='all'||a.dataset.role.split(',').includes(role.value)));
   if(!a.hidden)hits++;
  }
  section.hidden=!hits;n+=hits;
 }
 document.getElementById('count').textContent=n+' matching mechanics';
}
search.addEventListener('input',filter);role.addEventListener('change',filter);filter();
</script></html>''')
for path,text in [(d.parent/'raid-calls.html','\n'.join(parts)),(d/'CHANGES.md','\n'.join(review))]:
 if '--check' in sys.argv:
  if path.read_text(encoding='utf8')!=text+'\n':raise ValueError(path)
 else:path.write_text(text+'\n',encoding='utf8',newline='\n')
