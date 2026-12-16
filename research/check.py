"""Validate immutable submissions and optionally compare the release ZIP."""
from pathlib import Path
import json,re,sys,zipfile
d=Path(__file__).resolve().parent
def check(ok,why):
 if not ok:raise ValueError(why)
done=re.findall(r"^- (IRT-[a-zA-Z0-9-]+) ",(d/'IMPLEMENTED.md').read_text(encoding='utf8'),re.M)
check(len(set(done))==len(done),'duplicate implementation')
seen=set()
for f in sorted((d/'inbox').glob('*.json')):
 check(not f.is_symlink() and f.stat().st_size<=32000,f.name)
 x=json.loads(f.read_text(encoding='utf8'))
 k=x['id']
 check(k==f.stem==f"IRT-{x['encounter']}-{x['spell']}-{x['topic']}-{x['revision']}" and re.fullmatch(r'IRT-\d+-\d+-[a-z0-9-]+-[a-z0-9.]+',k),f.name)
 check(k not in seen and x['confidence'] in ('high','medium','low'),k)
 check(all(isinstance(x[j],str) and x[j].strip() for j in ('claim','evidence')),k)
 check(isinstance(x['sources'],list) and x['sources'] and all(s.startswith('https://') for s in x['sources']),k)
 seen.add(k)
print('Pending',sorted(seen-set(done)))
rows=json.loads((d/'MECHANIC_REVIEW.json').read_text(encoding='utf8'))['mechanics']
keys={(r['encounter'],r['name']) for r in rows}
check(len(keys)==len(rows)==len({r['id'] for r in rows}),'duplicate mechanic')
for r in rows:
 if r['old']!=r['new']:check(all(r.get(k) for k in ('why','mechanic','sources','confidence')),r['id'])
if len(sys.argv)>1:
 with zipfile.ZipFile(sys.argv[1]) as z:
  check(z.testzip() is None,'bad archive')
  t=json.loads(z.read('INTentRaidTimers/TimerData.json'))
  raw=z.read('INTentRaidTimers/Data.lua').decode()
  data={(b['id'],m['name']):m for b in t['bosses'] for m in b['spells']}
  check(keys==set(data),'different mechanic inventory')
  for r in rows:
   q=data[r['encounter'],r['name']]
   check(q.get('iconAction')==r.get('iconAction'),r['id'])
   check(q['action']==r['new'] and q['ids']==r['spellIds'] and q['auraIDs']==r['auraIds'],r['id'])
   check('action="'+r['new']+'"' in raw,r['id'])
print('Validated',len(rows),'mechanics')
