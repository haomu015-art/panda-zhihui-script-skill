from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
names=['panda-creative-os','panda-remix','panda-story','panda-ad','panda-trend']
errors=[]; copies=[]
for name in names:
 p=root/name/'SKILL.md'; q=root/name/'references/shared.md'
 if not p.is_file() or not q.is_file(): errors.append(name+': missing file'); continue
 s=p.read_text(encoding='utf-8'); copies.append(q.read_bytes())
 if not s.startswith('---\nname: '+name+'\ndescription: '): errors.append(name+': metadata mismatch')
 if 'references/shared.md' not in s: errors.append(name+': missing shared reference')
if len(set(copies))!=1: errors.append('shared rules diverged')
print('FAIL: '+ '; '.join(errors) if errors else 'PASS: 5 skill directories, metadata and shared copies')
sys.exit(bool(errors))
