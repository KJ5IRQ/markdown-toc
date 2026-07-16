"""Extract Markdown headings and anchors."""
import argparse,json,re,sys
from pathlib import Path

def main(argv=None):
 p=argparse.ArgumentParser(prog='markdown-toc');p.add_argument('input',nargs='?',default='-');p.add_argument('--format',choices=('text','json'),default='text');a=p.parse_args(argv)
 try: text=sys.stdin.read() if a.input=='-' else Path(a.input).read_text(encoding='utf-8')
 except (OSError,UnicodeError) as e: print(f'error: {e}',file=sys.stderr);return 2
 heads=[];seen={};dupes=[]
 for n,line in enumerate(text.splitlines(),1):
  m=re.match(r'^(#{1,6})\s+(.+?)\s*#*\s*$',line)
  if m:
   title=m.group(2); anchor=re.sub(r'[^a-z0-9 -]','',title.lower()).replace(' ','-'); seen[anchor]=seen.get(anchor,0)+1
   if seen[anchor]>1: dupes.append(anchor)
   heads.append({'line':n,'level':len(m.group(1)),'text':title,'anchor':anchor})
 out={'headings':heads,'duplicate_anchors':sorted(set(dupes))}
 if a.format=='json': print(json.dumps(out,sort_keys=True))
 else:
  for h in heads: print(f"{'  '*(h['level']-1)}- [{h['text']}](#{h['anchor']})")
 return 1 if dupes else 0
if __name__=='__main__':raise SystemExit(main())
