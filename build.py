# Build the single-file tool: python3 build.py
#   index.html       the published tool. It carries NO images: they are only ever added locally (drop a folder on the page).
#   Jeff.local.html  local-only copy with your pages embedded, if imgs.local.json exists (gitignored, never commit).
# Also copies Changelog and Usage from the vault (one way, vault -> repo). The vault is master.
import os,re
R='Vaults/2026-PkWr/40 Projects/Jeff'
V=os.environ.get('JEFF_VAULT') or next((p for p in (os.path.expanduser('~/'+R),os.path.expanduser('~/mnt/'+R)) if os.path.isdir(p)),'')
COPIES={'Changelog.md':'CHANGELOG.md','Usage.md':'docs/USAGE.md'}
def body(s):
    s=re.sub(r'\A---\n.*?\n---\n','',s,count=1,flags=re.S).strip()+'\n'
    return re.sub(r'^## Unreleased\n.*?(?=^## |\Z)','',s,flags=re.S|re.M).rstrip()+'\n'
for src,dst in COPIES.items():
    p=os.path.join(V,src)
    if not os.path.exists(p): print('vault note not found, kept existing',dst); continue
    os.makedirs(os.path.dirname(dst) or '.',exist_ok=True)
    open(dst,'w').write('<!-- Generated from the vault (40 Projects/Jeff/%s). Do not edit here. -->\n\n'%src+body(open(p).read()))
t=open('tpl.html').read()
open('index.html','w').write(t.replace('__IMAGES__','[]'))
if os.path.exists('imgs.local.json'):
    open('Jeff.local.html','w').write(t.replace('__IMAGES__',open('imgs.local.json').read()))
