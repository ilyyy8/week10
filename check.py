from pathlib import Path
from html.parser import HTMLParser
import re,math
p=Path(__file__).resolve().parents[1]
results=[]
def check(label,ok):
 results.append((label,bool(ok))); print(('PASS' if ok else 'FAIL')+' '+label)
ids=['FM01','FM02','FM03','FM06','FM07','FM08','FM09']
check('七份來源登錄',len(list((p/'raw').glob('FM*.md')))==7)
for id in ids:
 s=(p/'wiki'/f'{id}.md').read_text();check(id+' 來源與適用條件',f'../raw/{id}.md' in s and '常見錯誤' in s and (p/'raw'/f'{id}.md').exists())
check('FV',abs(100*1.1**2-121)<.01)
check('年金',abs(sum(500/1.1**t for t in range(1,4))-1243.43)<.01)
check('股利折現',abs(5/(.1-.05)-100)<.01)
check('CAPM',abs(.02+1.2*(.08-.02)-.092)<1e-9)
check('NPV',abs(-100+60/1.1+60/1.1**2-4.13)<.01)
check('IRR',abs(-100+60/1.1307+60/1.1307**2)<.01)
check('WACC',abs(.6*.1+.4*.05*(1-.2)-.076)<1e-9)
if '--pre' not in __import__('sys').argv:
 class Parser(HTMLParser):
  def __init__(self): super().__init__(); self.sections=0; self.links=[]
  def handle_starttag(self,tag,attrs):
   if tag=='section': self.sections+=1
   if tag=='a': self.links.append(dict(attrs).get('href',''))
 h=Parser();h.feed((p/'index.html').read_text());check('九頁 HTML',h.sections==9);check('HTML 來源連結',all((p/x).is_file() for x in h.links) and all(f'wiki/{id}.md' in h.links for id in ids))
print(f'{sum(v for _,v in results)}/{len(results)} passed')
raise SystemExit(not all(v for _,v in results))
