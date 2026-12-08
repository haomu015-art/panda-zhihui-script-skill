import json,sys
from pathlib import Path
try:
 r=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')); errors=[]
 for key in ['id','route','mechanism','concept','status','gates','execution','metrics','hypothesis']:
  if key not in r: errors.append('missing '+key)
 g=r.get('gates',{}); e=r.get('execution',{})
 for k in ['S0','L0','C0']:
  if g.get(k) not in ['PASS','FAIL','UNVERIFIED']: errors.append('invalid gate '+k)
 if r.get('status')=='qualified' and any(g.get(k)!='PASS' for k in ['S0','L0','C0']): errors.append('qualified record requires all gates PASS')
 if r.get('status')=='qualified' and any(not str(r.get('gate_evidence',{}).get(k,'')).strip() for k in ['S0','L0','C0']): errors.append('qualified record needs gate evidence')
 if type(e.get('candidate_count')) is not int or e['candidate_count']<0: errors.append('invalid candidate_count')
 for k in ['research_sources','program','audio']:
  if k not in e: errors.append('missing execution '+k)
 print('FAIL: '+'; '.join(errors) if errors else 'PASS: record structure only')
 sys.exit(bool(errors))
except (IndexError,OSError,ValueError,TypeError,AttributeError) as exc:
 print('FAIL: '+str(exc)); sys.exit(1)
